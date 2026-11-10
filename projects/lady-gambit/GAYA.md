# Gaya visual & audio: Lady Gambit

## Papan

- **2D, datar, diam.** Tidak ada zoom, pan, atau papan miring; yang bergerak hanya bidak dan efek.
- **Bidak:** dari repo [piece-packager](https://github.com/deverac/piece-packager), 10 set pilihan pengguna di `assets/pieces/` (ansuz, cases, chicago, fresca, governor, green, kosal, mpchess, smart, trendy). Pilih per episode lewat `PIECE_SET` di `tools/build.py` (atau env `PIECE_SET=kosal`). Lisensi tiap set di `assets/pieces/CREDITS.md`; cantumkan kredit set di deskripsi video. Chicago CC BY-ND: jangan diwarnai ulang. Set Staunton lama (`"staunton"`) tetap tersedia. Pratinjau semua set: `assets/pieces/perbandingan-set-bidak.jpg`.
- **Nama pemain:** hitam di atas papan, putih di bawah; yang sedang giliran jalan tampil lebih terang.

## 5 tema papan

Warna lembut dan feminin, diambil dari tema pastel skill `video-catur-reels`. Ganti tema setiap episode supaya feed beragam.

| Tema | Latar | Petak terang | Petak gelap | Sorotan |
|---|---|---|---|---|
| Rose | `#3A2531` | `#FDEFF2` | `#EFB6C5` | `#93C9A6` |
| Lavender | `#2A2440` | `#F2EEFB` | `#C6B8EA` | `#F3B97A` |
| Peach | `#3A2A23` | `#FEF1E7` | `#F3C2A4` | `#86C3B0` |
| Mint | `#1E3A30` | `#E9F6EE` | `#A9D8BC` | `#F2A48C` |
| Sky | `#1D2E40` | `#EAF4FC` | `#AACDEB` | `#F4AE79` |

## Efek setiap gerakan

- **Langkah biasa:** bidak melayang sedikit lalu mendarat dengan riak lembut di petak tujuan.
- **Makan bidak:** bidak yang dimakan pecah jadi partikel kecil berwarna sorotan.
- **Skak:** raja berdenyut dengan cincin merah muda.
- **Rokade, promosi:** kilau singkat di bidak yang bergerak.
- **Skakmat:** papan sedikit meredup, raja yang kalah bergetar, dan teks besar "Checkmate".

## Garis ancaman & rencana

Disinkronkan dengan voiceover: garis muncul tepat saat Lady Gambit menyebut ancamannya, lalu hilang setelah kalimatnya selesai.

| Jenis | Bentuk | Warna |
|---|---|---|
| Ancaman ke bidak/petak | Panah tegas | Merah muda tua / koral |
| Rencana / langkah berikutnya | Panah putus-putus | Warna sorotan tema |
| Petak penting | Lingkaran atau kotak berpendar | Warna sorotan tema |
| Jebakan | Panah putus-putus + ikon "?!" kecil | Ungu |

**Wajib (pengguna, 2026-11-05):** setiap kali naskah menyebut serangan, ancaman, pin, kejaran, incaran, atau tekanan (attack, hit, threaten, pin, chase, kick, aim, eye, target, pressure, fork, skewer), papan harus menampilkan panahnya, muncul tepat di kata itu. `tools/make_lines.py` menolak baris seperti itu bila tidak punya `fx` arrow, dan menyarankan kandidat panah dari posisi (bidak yang diserang, pin baru). Baris yang memakai kata itu tanpa maksud menyerang (mis. "safe from any pin") diberi `na=True`.

- **Panah kuda berbentuk L**, mengikuti jalan kuda: kaki panjang dulu (2 petak), lalu kaki pendek (1 petak). `build.py` menggambarnya otomatis bila jarak from→to adalah langkah kuda; cukup tulis `arrow=["c4", "e3"]`.
- Panah lain lurus. Ancaman yang terhalang bidak (x-ray, dua benteng mengincar petak di balik bidak) memakai `kind="plan"` (putus-putus), bukan ancaman tegas.
- **Panah mengikuti papan (pengguna, 2026-11-05, ep 08):** `build.py` otomatis menunda panah sampai bidaknya mendarat di petak asal (kalau kata `at` terucap lebih dulu), dan menghapusnya begitu ada langkah yang menyentuh petak asal/tujuan, atau saat langkah berikutnya dimulai (minimal tampil 1,6 detik, `ARROW_MIN`). Panah boleh lama hanya saat papan diam dan Riva/narator masih menjelaskan.
- Sesudah build, jalankan `uv run --with chess python tools/arrow_audit.py episodes/NN-...`: menandai EMPTY-FROM (panah dari petak kosong, harus 0), NO-TARGET (wajar untuk petak mat/jebakan), MOVES (langkah yang terjadi selama panah tampil) dan LONG (> 6 detik).
- Kata `at` harus diucapkan setelah bidaknya mendarat (sesudah kata cue langkah itu), supaya panah tidak muncul dari petak kosong.

## Huruf

- Judul: Bitter
- Teks / caption: Work Sans
- Tag & label: DM Mono

## Teks di layar

- Tempat dan tahun di atas judul, rata tengah (mis. "LONDON · 1851"). Rubrik tidak ditampilkan.
- Judul "Surname vs Surname" dan tanggal/event
- Caption voiceover per kata (posisi di luar papan, tidak menutup bidak)
- Penutup: "Final position" + cara partai berakhir

## Audio

- **Voiceover:** Lady Gambit, di atas semua suara lain.
- **Suara bidak:** langkah, makan, skak, rokade, promosi, skakmat (`assets/sfx/`).
- **Musik:** latar ringan dan playful, volume kecil di bawah voiceover (`assets/music/`, belum ada).
- **SFX efek:** pop, whoosh, dan sparkle lembut untuk efek gerakan (`assets/sfx/`).
