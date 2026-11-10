# Lady Gambit

- **Dibuat:** 2026-11-04
- **Bahasa:** Inggris (semua teks di layar dan voiceover)
- **Format:** Reels 9:16 (1080×1920)

## Konsep seri

Video ulasan partai catur di papan 2D, dibawakan Lady Gambit. Ia mengulas partai yang sudah berlangsung, bukan berkomentar seperti siaran langsung: menjelaskan maksud langkah penting, apa yang diancam dan dikorbankan, sementara garis ancaman dan efek di papan muncul pas dengan ucapannya. Durasi tidak ditentukan di awal; setiap langkah mendapat waktu yang cukup untuk dinikmati (minimal 2,8 detik per langkah, gerak bidak 0,5 detik). Partai yang berakhir dengan menyerah ditutup dengan ulasan "seandainya dilanjutkan": variasi Stockfish dimainkan di papan dengan label IF BLACK/WHITE PLAYED ON, lalu papan kembali ke posisi akhir (lines.json: `whatif` + `rewind`, lihat episode 02).

## Rubrik

Rubrik hanya untuk pengelompokan internal (nama folder, katalog). **Tidak ditampilkan di video.**

| Rubrik | Isi | Sumber partai |
|---|---|---|
| **Classic Games** | Pertandingan lawas yang legendaris | PGN partai sejarah (pemain asli, langkah divalidasi) |
| **Recent Games** | Pertandingan terbaru dari berbagai event | PGN dari pengguna (lichess/chess.com → Copy PGN) |
| **Bot Games** | Partai yang dibuat Claude sendiri: dua pemain ber-Elo 2400 dengan langkah penuh jebakan dan taktik yang seru ditonton | Dibuat dan divalidasi dengan engine; nama pemain fiktif, jelas ditandai sebagai bot |

## Pola episode

1. **Hook** (±3 dtk): judul partai, tempat dan tahun, serta satu kalimat pancingan dari Lady Gambit. **Tidak ada bidak yang bergerak sampai Riva selesai mengucapkan hook** (build.py berhenti dengan error kalau langkah pertama mulai sebelum hook selesai + 0,6 dtk).
2. **Pembukaan**: langkah awal dimainkan dengan tempo nyaman, ulasan singkat.
3. **Momen kunci**: tempo melambat; garis ancaman, rencana, dan jebakan dijelaskan.
4. **Klimaks**: taktik atau kombinasi pemenang dengan efek paling besar.
5. **Penutup**: posisi akhir, cara partai berakhir, dan salam penutup Lady Gambit.

## Penamaan episode

`episodes/NN-rubrik-putih-vs-hitam`, contoh `01-classic-anderssen-vs-kieseritzky`, `02-bot-ruby-vs-onyx`.

## Daftar episode

Semua partai yang sudah dibuat (Classic, Recent, Bot) tercatat di [games.csv](games.csv), dibangun dari `episodes/*/game.pgn`. Baris dengan `source=cowork` adalah 21 partai Classic yang sudah dijadikan video lebih dulu di Cowork (skill `video-catur-reels`, file di `Documents/ladygambit/sudah jadi/`). PGN-nya tidak tersimpan, jadi pengecekan ganda untuk baris itu memakai nama belakang pemain dan tahun. Kolom title, status, piece_set, theme, made, video, dan notes diisi tangan dan tetap dipertahankan saat CSV dibangun ulang.

- **Sebelum memilih atau membuat partai baru**, cek dulu apakah partai itu sudah pernah dibuat:
  `uv run --with chess python tools/games_csv.py calon.pgn` (exit 1 dan "DUPLICATE" berarti sudah ada). Partai dianggap ganda kalau urutan langkahnya identik, atau nama belakang kedua pemain dan tahunnya sama.
- **Setelah episode baru punya `game.pgn`**, jalankan `uv run --with chess python tools/games_csv.py` untuk memperbarui CSV.
- Partai yang sengaja dibuat ulang ditandai `remake:<no>` di kolom notes (contoh: episode 01 = remake C00, keputusan pengguna), supaya tidak dilaporkan sebagai ganda.
- Untuk Bot Games, cek juga kolom `moves` agar pembukaan dan jebakan utama tidak berulang terlalu mirip.

## Aturan waktu (build.py)

- **Suara Riva tidak pernah dipotong atau dijeda di tengah kalimat.** Jeda hanya boleh ada di antara kalimat. Memotong suara per frasa terdengar seperti glitch (dicoba 2026-11-05, ditolak pengguna).
- Langkah yang disebut di naskah jatuh tepat di katanya lewat `cues`, walaupun baru saja ada langkah lain. Langkah putih dan hitam boleh langsung berurutan, misalnya "After Black's c6, it went on to h5" (minimal `MIN_PLY` 1 dtk). Riva tidak boleh mendahului papan.
- **Tempo lambat dijaga oleh naskah, bukan oleh jeda:** rata-rata sekitar 2,8 dtk per langkah dalam satu partai. Langkah yang tidak disebut mendapat `GAP` 2,8 dtk.
- Tidak ada langkah yang dimainkan di bawah suara kalimat sebelumnya, terutama hook (`CLEAR` 0,6 dtk). Build berhenti dengan error kalau langkah pertama mulai sebelum hook selesai. `MOVE` (gerak bidak) 0,5 dtk.
- **Naskah mengikuti tempo:** satu kalimat untuk 1–3 langkah, sekitar 6–8 kata per langkah (±2,8 dtk suara), dan setiap langkah disebut atau digambarkan sehingga bisa diberi cue. Jangan satu kalimat pendek untuk banyak langkah, karena papan akan berjalan lama tanpa suara. Langkah yang disebut berdekatan boleh, karena bidaknya akan langsung menyusul. Setelah build, cek rata-rata detik per langkah dan jeda antarkalimat (ideal ≤1,5 dtk, kecuali saat papan kembali ke posisi akhir).
- Episode baru menyalin `tools/build.py` dari episode terbaru (sekarang episode 02), bukan dari episode 01.

## Setelah build

Setiap kali episode selesai dibuild, tampilkan dulu URL Studio-nya ke pengguna untuk dilihat, sebelum menawarkan render:

```bash
npx --yes hyperframes@0.9.10 preview --background
npx --yes hyperframes@0.9.10 preview --status
```

Jalankan di folder episode, lalu berikan tautan Studio (contoh `http://localhost:3003/#project/<folder-episode>`). Hentikan dengan `preview --stop` kalau sudah tidak dipakai.

## Hal yang belum diputuskan

- **Durasi:** batas Reels 90 detik / 3 menit, atau dipotong jadi beberapa bagian untuk partai panjang.
- **Mesin render:** HyperFrames (seperti seri Vatih) atau melanjutkan renderer skill `video-catur-reels`.
