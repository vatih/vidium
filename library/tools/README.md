# Tools

## cutout.py — hapus background + stroke → PNG transparan

```bash
python library/tools/cutout.py foto.jpg                         # stroke putih 12 px
python library/tools/cutout.py foto.jpg --stroke 24 --color "#ffd400"
python library/tools/cutout.py folder_foto/ --out hasil/        # satu folder sekaligus
python library/tools/cutout.py foto.jpg --stroke 0              # cuma hapus background
```

Hasil: `<nama>_cutout.png` (atau di folder `--out`), sudah dipotong rapat ke subjek.

| Opsi | Default | Fungsi |
| --- | --- | --- |
| `--stroke` | 12 | tebal stroke (px), 0 = tanpa stroke |
| `--color` | white | warna stroke, nama atau `#hex` |
| `--smooth` | 0.6 × stroke | kehalusan garis stroke, 0 = ikuti tepi persis |
| `--model` | birefnet-portrait | `isnet-general-use` lebih ringan, `birefnet-general` untuk benda |
| `--alpha-matting` | off | haluskan tepi rambut (lebih lambat) |
| `--margin` | 0 | ruang kosong di sekeliling hasil |
| `--no-trim` | off | jangan potong area transparan |
| `--stroke-all-edges` | off | tetap kasih stroke di sisi tempat badan terpotong bingkai foto |
| `--max-side` | 0 | perkecil foto dulu (px sisi terpanjang) |

Sisi foto yang memotong badan (misal foto setengah badan) otomatis dibiarkan rata tanpa stroke.

Butuh `pip install rembg`. Model BiRefNet-portrait (973 MB) ada di `~/.rembg/models/`, sekitar 20 detik per foto di CPU.
