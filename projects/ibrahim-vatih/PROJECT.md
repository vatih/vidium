# Ibrahim Vatih

- **Dibuat:** 2026-11-04
- **Platform:** Instagram @vatih
- **Format:** Reels 9:16 (1080×1920), ±60–80 detik per episode (Selancar bebas), VO 1,2x, tanpa subtitle
- **Cover:** wajib di setiap episode (`cover.png`, lihat GAYA.md → Cover)

## Konsep seri

Insight bisnis dan marketing dari pengalaman Ibrahim Vatih, dijelaskan dengan ilustrasi (2D flat sejak episode 02) supaya konsep yang abstrak terlihat konkret.

## Penonton

Pelaku usaha dan praktisi marketing.

## Rubrik (disepakati 2026-11-10)

Setiap episode masuk ke satu rubrik. Tiap rubrik punya wilayah, nada, dan pola sendiri, supaya ciri khasnya terasa. Benang merah seri tetap sama di semua rubrik: gaya 2D flat, tempo 1,2x, SFX, gaya bahasa Vatih, dan penutup "Menurut saya ... Semoga bermanfaat." Ciri visual per rubrik ada di GAYA.md → Rubrik.

| Rubrik | Wilayahnya | Episode |
|---|---|---|
| **Bedah Strategi** | Mesin bisnis: model bisnis, distribusi, operasional, keunggulan | 01, 03, 05 |
| **Markethink** | Cara berpikir marketing, yaitu kenapa orang membeli: positioning, psikologi pembeli, branding, pesan | 04 |
| **Nekonomi** | Aneka ragam dunia ekonomi sehari-hari: uang, harga, inflasi, rantai nilai | 06 |
| **Buku Seru** | Satu buku diulas detail, tapi tetap mudah dipahami | – (Make It Stick ditunda) |
| **Growth Mindset** | Cara berpikir dalam entrepreneurship, supaya penonton bisa unlock mindset-nya | 02, 07 |
| **Selancar** | Membedah hal seru dan menarik yang ada di internet | 08, 09 |

### Bedah Strategi
- **Nada:** analitis, satu konsep dibongkar sampai kelihatan mesinnya.
- **Pola:** hook → konsep → contoh nyata → harganya/risikonya → kunci → pilihan → penutup.
- **Yang ditonjolkan:** trade-off. Setiap strategi ada harganya.

### Markethink
- **Nada:** membongkar logika di balik keputusan brand atau perilaku pembeli.
- **Pola:** keputusan brand/perilaku yang tampak aneh → logika di baliknya → prinsip marketing-nya → cara memakainya di bisnis penonton → penutup.
- **Beda dengan Bedah Strategi:** Markethink membahas *kenapa orang membeli*, Bedah Strategi membahas *bagaimana bisnis berjalan*.

### Nekonomi
- **Nada:** gamblang, berbasis angka.
- **Pola:** dibuka dengan satu angka atau harga → diikuti/dihitung langkah demi langkah → momen "oh, ternyata segitu" → artinya buat pelaku usaha → penutup.

### Buku Seru
- **Nada:** mengulas detail tapi ringan, bukan sekadar meringkas.
- **Pola:** sampul buku dan sumbernya di awal → 2–4 ide bernomor → tiap ide ditarik ke konteks pelaku usaha di sini → penutup. Boleh lebih panjang dari rubrik lain.
- **Sumber:** sebut judul, penulis, dan tahun. Naskah ditulis ulang, tidak menyalin ulasan orang lain.

### Growth Mindset
- **Nada:** normatif dan lugas, **bukan cerita pribadi**. Kalimat ditujukan ke penonton ("kita", "kamu", atau kalimat umum). "Saya" cukup di penutup "Menurut saya ...".
- **Topik:** cara melihat risiko, kegagalan, peluang, skala, waktu, keputusan, dan sejenisnya.
- **Pola:** anggapan umum → kenapa anggapan itu menjebak → cara pandang yang lebih tepat → cara mempraktikkannya → penutup.

### Selancar
- **Nada:** penasaran dan menjelajah, seperti mengajak penonton ikut googling.
- **Pola:** pertanyaan/temuan yang menarik → pencarian di internet → cuplikan halaman yang dibedah → kesimpulan dan pelajarannya → penutup.
- **Sumber:** setiap cuplikan web atau URL yang ditampilkan disebut sumbernya di layar. Teks dari halaman orang lain tidak dikutip panjang.
- **Durasi:** bebas, tidak ikut patokan ±60–80 detik. Yang penting semua informasi termuat dan tetap enak ditonton (disepakati 2026-11-11).
- **Gaya visual:** infinite canvas dengan satu gerakan kamera tanpa potongan, dikombinasi zoom-through untuk masuk ke lapisan berikutnya. Di akhir kamera mundur dan seluruh jejak penjelajahan terlihat sebagai satu peta.

## Pola episode

Pola dasar (dipakai Bedah Strategi): hook → konsep → contoh nyata → harganya/risikonya → kunci → pilihan → penutup ("Menurut saya ... Semoga bermanfaat."). Rubrik lain memakai polanya sendiri (lihat Rubrik di atas).

## Alur produksi episode (wajib, sejak episode 03)

Setiap langkah yang bertanda **ACC** harus disetujui pengguna dulu sebelum lanjut.

1. **Naskah voiceover → ACC.** Ditulis dengan gaya Vatih ("udah", "kalo", dll.), satu blok = satu paragraf/scene, lengkap dengan ide visual. Pengguna review dan revisi sampai oke.
2. **Bikin voiceover.** ElevenLabs per paragraf/scene, cek transkrip, gabung 1,2x dengan ffmpeg (`tools/assemble.py`). Kirim `vo-preview.mp3` untuk didengar.
3. **Bikin animasi → ACC.** Bangun scene (`tools/build.py`), check + snapshot, buat cover, lalu buka preview Studio. Pengguna review di preview dan minta revisi sampai oke.
4. **Baru render MP4.** Render hanya setelah animasi di-ACC. Status di tabel episode dan NASKAH.md diperbarui.

## Daftar episode

| No | Judul | Rubrik | Status | Cover |
|---|---|---|---|---|
| 01 | Distribusi yang Mendekat ke Market | Bedah Strategi | v2 (3D) sudah dirender | belum ada |
| 02 | Bisnis Ngga Harus Besar | Growth Mindset | v3 (2D, 1,2x) sudah dirender | [cover.png](episodes/02-bisnis-ngga-harus-besar/cover.png) |
| 03 | Competitive Advantage yang Sulit Ditiru | Bedah Strategi | v2 (2D, 1,2x, 2:22) sudah dirender | [cover.png](episodes/03-competitive-advantage-yang-sulit-ditiru/cover.png) |
| 04 | Strategi Nomor Dua Wings | Markethink | v1 (2D, 1,2x, 2:09) sudah dirender | [cover.png](episodes/04-strategi-nomor-dua-wings/cover.png) |
| 05 | Model Bisnis Sewa | Bedah Strategi | v1 (2D, 1,2x, 2:40) sudah dirender | [cover.png](episodes/05-model-bisnis-sewa/cover.png) |
| 06 | Perjalanan Uang Rp100.000 | Nekonomi | v1 (2D, 1,2x, 2:50) sudah dirender | [cover.png](episodes/06-perjalanan-uang-100-ribu/cover.png) |
| 07 | Laku Belum Tentu Untung | Growth Mindset | draf naskah, menunggu ACC | belum |
| 08 | Utang Rp40 Triliun Dijamin Saham, Emang Boleh? | Selancar | v1 (2D, 16:9 YouTube, 1,2x, 4:52) sudah dirender | [cover.png](episodes/08-utang-40-triliun-dijamin-saham/cover.png) |
| 09 | Cara Pengusaha Ngecilin Pajak | Selancar | draf naskah, menunggu ACC | belum |
| – | Cara Belajar yang Bikin Ilmu Nempel (`episodes/_ditunda/`) | Buku Seru | ditunda, draf naskah | belum |
