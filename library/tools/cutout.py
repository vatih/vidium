"""Cutout: hapus background foto, kasih stroke di pinggir siluet, simpan PNG transparan.

Contoh:
    python library/tools/cutout.py foto.jpg
    python library/tools/cutout.py foto.jpg --stroke 16 --color "#ffd400"
    python library/tools/cutout.py folder_foto/ --out hasil/ --stroke 0
    python library/tools/cutout.py foto.jpg --model isnet-general-use   # lebih ringan

Hasil default: <nama>_cutout.png di sebelah file aslinya.

Catatan:
- Model pertama kali dipakai akan diunduh sekali ke ~/.rembg/models/, setelah itu offline.
  birefnet-portrait (default) sudah terunduh (973 MB).
- Sisi foto yang memotong badan (misal foto setengah badan, badan terpotong di bawah)
  otomatis dibiarkan rata tanpa stroke, supaya tidak ada garis aneh di potongan.
  Matikan dengan --stroke-all-edges.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageColor, ImageOps
from scipy import ndimage

IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff", ".heic"}

_sessions: dict = {}


def get_session(model: str):
    if model not in _sessions:
        from rembg import new_session
        _sessions[model] = new_session(model)
    return _sessions[model]


def remove_bg(img: Image.Image, model: str, alpha_matting: bool) -> Image.Image:
    from rembg import remove
    kwargs = {}
    if alpha_matting:
        kwargs = dict(alpha_matting=True, alpha_matting_foreground_threshold=240,
                      alpha_matting_background_threshold=10, alpha_matting_erode_size=10)
    return remove(img, session=get_session(model), **kwargs).convert("RGBA")


def touching_edges(alpha: np.ndarray, frac: float = 0.03) -> dict[str, bool]:
    """Sisi gambar yang 'memotong' subjek (subjek menempel di tepi foto)."""
    solid = alpha > 128
    h, w = solid.shape
    return {
        "top": solid[0, :].sum() > frac * w,
        "bottom": solid[-1, :].sum() > frac * w,
        "left": solid[:, 0].sum() > frac * h,
        "right": solid[:, -1].sum() > frac * h,
    }


def add_stroke(rgba: Image.Image, width: int, color: tuple[int, int, int],
               keep_cut_edges: bool, smooth: float = 0.0) -> Image.Image:
    if width <= 0:
        return rgba
    edges = touching_edges(np.asarray(rgba)[:, :, 3])
    pad = width + 4
    canvas = ImageOps.expand(rgba, border=pad, fill=(0, 0, 0, 0))
    arr = np.asarray(canvas).astype(np.float32) / 255.0
    a = arr[:, :, 3]

    # Siluet dihaluskan dulu supaya helai rambut tipis tidak bikin stroke bergerigi.
    base = ndimage.gaussian_filter(a, sigma=smooth) if smooth > 0 else a
    # Jarak tiap piksel ke siluet -> stroke yang halus (anti-alias 1 px).
    # Ambang rendah (0.2) supaya siluet halus tetap menutup helai rambut, tidak menyusut.
    dist = ndimage.distance_transform_edt(base < (0.2 if smooth > 0 else 0.5))
    stroke_a = np.clip(width + 0.5 - dist, 0.0, 1.0)
    stroke_a = np.maximum(stroke_a, a)  # isi juga area di bawah subjek

    # Subjek di atas lapisan stroke (alpha "over").
    sc = np.array(color, dtype=np.float32) / 255.0
    out_a = a + stroke_a * (1.0 - a)
    out_rgb = (arr[:, :, :3] * a[..., None] + sc * (stroke_a * (1.0 - a))[..., None])
    out_rgb = np.divide(out_rgb, out_a[..., None], out=np.zeros_like(out_rgb),
                        where=out_a[..., None] > 0)
    out = np.dstack([out_rgb, out_a])
    img = Image.fromarray((np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8), "RGBA")

    if keep_cut_edges:
        # Potong lagi padding di sisi yang memotong badan, supaya rata tanpa stroke.
        w, h = img.size
        l = pad if edges["left"] else 0
        t = pad if edges["top"] else 0
        r = w - pad if edges["right"] else w
        b = h - pad if edges["bottom"] else h
        img = img.crop((l, t, r, b))
    return img


def trim(img: Image.Image, margin: int) -> Image.Image:
    bbox = img.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if not bbox:
        return img
    l, t, r, b = bbox
    w, h = img.size
    return img.crop((max(0, l - margin), max(0, t - margin),
                     min(w, r + margin), min(h, b + margin)))


def process(src: Path, dst: Path, args) -> None:
    img = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    if args.max_side and max(img.size) > args.max_side:
        img.thumbnail((args.max_side, args.max_side), Image.LANCZOS)
    cut = remove_bg(img, args.model, args.alpha_matting)
    color = ImageColor.getrgb(args.color)[:3]
    smooth = args.smooth if args.smooth is not None else args.stroke * 0.6
    out = add_stroke(cut, args.stroke, color, keep_cut_edges=not args.stroke_all_edges,
                     smooth=smooth)
    if not args.no_trim:
        out = trim(out, args.margin)
    dst.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst, "PNG", optimize=True)
    print(f"ok  {src.name} -> {dst}  ({out.size[0]}x{out.size[1]})")


def collect(inputs: list[str]) -> list[Path]:
    files: list[Path] = []
    for s in inputs:
        p = Path(s)
        if p.is_dir():
            files += sorted(f for f in p.iterdir() if f.suffix.lower() in IMG_EXT
                            and not f.stem.endswith("_cutout"))
        elif p.is_file():
            files.append(p)
        else:
            print(f"skip  {s} (tidak ditemukan)", file=sys.stderr)
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description="Hapus background + stroke -> PNG transparan")
    ap.add_argument("inputs", nargs="+", help="file foto atau folder")
    ap.add_argument("--out", help="folder output (default: sebelah file asli)")
    ap.add_argument("--stroke", type=int, default=12, help="tebal stroke dalam px (0 = tanpa stroke)")
    ap.add_argument("--color", default="white", help="warna stroke: nama atau #hex")
    ap.add_argument("--smooth", type=float, default=None,
                    help="kehalusan garis stroke (default 0.6 x tebal stroke, 0 = ikuti tepi persis)")
    ap.add_argument("--model", default="birefnet-portrait",
                    help="model rembg: birefnet-portrait (paling rapi untuk orang), "
                         "isnet-general-use (ringan, umum), birefnet-general (benda)")
    ap.add_argument("--alpha-matting", action="store_true", help="haluskan tepi rambut (lebih lambat)")
    ap.add_argument("--margin", type=int, default=0, help="ruang kosong di sekeliling hasil (px)")
    ap.add_argument("--no-trim", action="store_true", help="jangan potong area transparan berlebih")
    ap.add_argument("--stroke-all-edges", action="store_true",
                    help="tetap kasih stroke di sisi yang memotong badan")
    ap.add_argument("--max-side", type=int, default=0, help="perkecil foto dulu ke sisi terpanjang ini (px)")
    args = ap.parse_args()

    files = collect(args.inputs)
    if not files:
        print("Tidak ada foto untuk diproses.", file=sys.stderr)
        return 1
    for f in files:
        dst = (Path(args.out) if args.out else f.parent) / f"{f.stem}_cutout.png"
        try:
            process(f, dst, args)
        except Exception as e:  # lanjut ke foto berikutnya
            print(f"gagal  {f.name}: {e}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
