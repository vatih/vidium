# Bikin Otak Ketagihan Belajar

- **Seri:** Ibrahim Vatih
- **Rubrik:** Growth Mindset
- **Format:** Reels 9:16 (1080×1920)
- **Dibuat:** 2026-11-13
- **Status:** v1 dirender: `renders/otak-ketagihan-belajar-v1.mp4` (3:08, 1080×1920, 30 fps)
- **Durasi:** 3:08 di 1,2x (VO)
- **Sumber ide:** video "6 Kebiasaan Bikin Otak Ketagihan Belajar (Kaya Ketagihan Scroll)" (Ninda Fer, YouTube 3ieASGCGPdg). Transkrip ada di `sumber/transkrip-youtube.txt`. Naskah ditulis ulang dengan contoh pelaku usaha. Cerita pribadi pembuat video (IPK, CFA, S2, suami) tidak dipakai.

## Alur (centang tiap langkah)

- [x] 1. Naskah voiceover di-ACC pengguna
- [x] 2. Voiceover dibuat dan dicek (`vo-preview.mp3`)
- [x] 3. Animasi + cover di-ACC pengguna di preview Studio
- [x] 4. Render MP4

## Tujuan episode

Penonton berhenti menganggap dirinya "malas" atau "ngga bisa fokus" tiap kali belajar terasa berat. Mereka paham bahwa ini soal kalibrasi dopamin, lalu pulang membawa enam kebiasaan untuk mendesain ulang cara belajar: reset sebelum mulai, alasan yang spesifik, tempat khusus, rival yang sehat, ingat ulang, dan catat progres.

## Pola Growth Mindset

Anggapan umum (blok 01) → kenapa menjebak (blok 02–03) → cara pandang yang tepat (akhir blok 03) → cara mempraktikkannya (blok 04–09) → penutup "Menurut saya ..." (blok 10). Nada normatif. "Saya" hanya ada di penutup.

## Catatan fakta

- **Dopamin dan antisipasi:** dopamin lebih terkait dengan dorongan mengejar dan antisipasi hadiah daripada rasa senang saat hadiah didapat. Di naskah disederhanakan jadi "zat pengen".
- **Pleasure-pain balance:** Anna Lembke, psikiater Stanford, buku *Dopamine Nation* (2021). Setelah lonjakan, kadar turun di bawah titik normal dulu sebelum kembali. Makin tinggi lonjakan, makin dalam turunnya.
- **Motivasi awet:** Daniel H. Pink, *Drive* (2009). Tiga unsur: otonomi, penguasaan (mastery), dan tujuan (purpose). Di naskah ditulis "rasa punya kendali, rasa makin jago, dan tahu buat apa".
- **Lingkungan:** James Clear, *Atomic Habits* (2018), menyebut lingkungan sebagai "tangan tak terlihat" yang membentuk perilaku. Hukum keempat "make it satisfying" dan habit tracker juga dari buku yang sama.
- **Rival:** Po Bronson & Ashley Merryman, *Top Dog: The Science of Winning and Losing* (2013). Rival yang setara mendorong performa.
- **Ingat ulang:** Brown, Roediger, McDaniel, *Make It Stick* (2014). Retrieval, spacing, elaboration. **Catatan:** episode Buku Seru *Make It Stick* masih ditunda di `_ditunda/`. Di sini cukup satu blok singkat, supaya episode itu tetap punya ruang kalau dilanjutkan.
- **Pomodoro:** 25 menit fokus, 5 menit istirahat (Francesco Cirillo).
- Tidak ada angka statistik yang dipakai.

## Catatan VO

- "HP" ditulis "hape" di naskah, supaya dibaca ala Indonesia.
- "reset" di blok 04 ditulis "riset" di `tools/lines_tts.json` (teks untuk ElevenLabs). Versi "reset" terbaca "resep", versi "ri-set" terbaca "risak". `tools/lines.json` tetap menulis "reset".
- Judul buku berbahasa Inggris (*Dopamine Nation*, *Drive*, *Atomic Habits*, *Top Dog*, *Make It Stick*) perlu dicek pengucapannya setelah generate.

## Gaya visual

Motif Growth Mindset, yaitu dua cara pandang yang dikontraskan. Benang merahnya **satu grafik garis dopamin** yang ditelusuri titik demi titik (aturan GAYA.md). Di blok 02 garisnya naik pelan lalu jatuh di bawah garis putus-putus "titik normal". Di blok 03 dua garis dibandingkan: scroll (tinggi, cepat, jatuh dalam) vs belajar (kecil, pelan), lalu garis titik normal ikut turun. Blok 04–09 jadi enam kartu bernomor. Tiap kartu punya satu ilustrasi dan satu aksi kecil, dan nomornya ditumpuk vertikal di pinggir supaya kelihatan progresnya. Di blok 10 keenam kartu mengecil jadi checklist yang tercentang satu per satu.

## Catatan produksi

- Mesin animasi `tools/board.py` (dari ep 10) + `tools/build.py`. Baris atas P1–P3 (hook, dopamin, scroll vs belajar), lalu grid 3×2 enam kebiasaan (P4–P9). Di blok 10 kamera mundur ke grid dan tiap kebiasaan dicentang, lalu ke kartu penutup P10.
- Foto/gambar dari pencarian web (Bing Images, karena Google Images memblokir akses otomatis), dijadikan stiker potongan. Daftar sumber di `assets/SUMBER.md`. Kandidat yang ada watermark-nya tidak dipakai.

## Naskah

Satu blok = satu potong VO (`tools/lines.json`).

### 01 · Hook, anggapan umum

> Scroll dua jam, ngga berasa. Buka buku sepuluh menit, udah pengin nyerah. Biasanya kita langsung nyalahin diri sendiri. Kurang disiplin, ngga bisa fokus. Padahal, waktu scroll dan waktu belajar, otak kita digerakin zat yang sama. Namanya dopamin.

Visual: label GROWTH MINDSET 1–2 detik. Dua sisi dikontraskan.. kiri ponsel dengan jam "2 jam" yang berputar cepat, kanan buku dengan jam "10 menit" dan wajah lelah. Label "kurang disiplin?" dan "ngga bisa fokus?" diketik lalu dicoret. Kata "dopamin" muncul besar di tengah.

### 02 · Cara kerja dopamin

> Dopamin itu bukan zat senang. Lebih tepatnya, zat pengen. Dia naik justru waktu kita nunggu sesuatu yang menyenangkan, bukan pas udah dapet. Menurut psikiater Anna Lembke di buku Dopamine Nation, tiap kali naik, dia bakal turun sampai di bawah titik normal, baru pelan-pelan balik. Makin tinggi naiknya, makin dalam jatuhnya.

Visual: garis putus-putus "titik normal" tergambar. Garis dopamin ditelusuri naik saat "nunggu", turun menembus titik normal, lalu pelan balik. Label "pengen", bukan "senang". Kartu sumber kecil "Dopamine Nation, Anna Lembke".

### 03 · Kenapa belajar jadi berat

> Scroll bikin dopamin naik tinggi berkali-kali dalam semenit, karena konten berikutnya ngga ketebak. Habis itu jatuhnya dalam, makanya selesai scroll malah berasa hampa. Kalo kejadian tiap hari, titik normalnya ikut turun. Belajar, yang naiknya kecil dan pelan, jadi berasa hambar. Jadi masalahnya bukan malas. Kalibrasinya yang geser. Dan kabar baiknya, kebiasaan bisa didesain ulang. Ada enam caranya.

Visual: dua garis ditelusuri berdampingan.. "scroll" (gerigi tinggi rapat, jatuh dalam) dan "belajar" (bukit kecil landai). Label "hampa" di lembah. Garis titik normal turun pelan. Stempel "bukan malas", lalu label "kalibrasi geser". Angka 1–6 muncul ditumpuk vertikal di pinggir.

### 04 · Satu, reset sebelum mulai

> Pertama, reset dulu sebelum mulai. Tiga puluh menit pertama setelah bangun, jauhin layar. Sebelum belajar, bayangin diri kita selesai dengan puas, biar dopaminnya naik duluan. Terus pake Pomodoro. Dua puluh lima menit fokus, lima menit istirahat. Istirahatnya minum atau peregangan, bukan buka hape.

Visual: kartu nomor 1. Ponsel terbalik dengan label "30 menit tanpa layar". Gelembung pikiran "selesai dengan puas" dengan garis dopamin kecil naik. Timer bundar 25 | 5 terisi. Ikon gelas air dan peregangan muncul, ikon ponsel dicoret.

### 05 · Dua, alasan yang spesifik

> Kedua, cari alasan yang spesifik. Daniel Pink di buku Drive bilang, motivasi yang awet datang dari tiga hal. Rasa punya kendali, rasa makin jago, dan tahu buat apa. "Penting buat bisnis" itu terlalu umum. "Biar bulan depan bisa baca laporan keuangan sendiri", nah, itu otak punya target yang jelas buat dikejar.

Visual: kartu nomor 2. Tiga label ditumpuk vertikal.. Punya kendali / Makin jago / Tahu buat apa. Dua kartu alasan dibandingkan.. "penting buat bisnis" buram, "baca laporan keuangan sendiri, bulan depan" tajam dengan target papan panah.

### 06 · Tiga, tempat khusus

> Ketiga, atur tempatnya. James Clear di Atomic Habits bilang, lingkungan itu tangan tak kelihatan yang ngebentuk kebiasaan. Kasur ngirim sinyal istirahat. Ruang tengah yang rame ngirim sinyal ngobrol. Jadi pilih satu tempat yang cuma buat fokus. Dan hape jangan di sebelah, walau udah di-silent. Cukup satu gerakan tangan, fokusnya ilang.

Visual: kartu nomor 3. Kasur dengan gelembung "istirahat", sofa dengan gelembung "ngobrol". Meja belajar dengan lampu menyala dan label "cuma buat fokus". Ponsel di sebelah buku, panah tangan menjangkau, lalu ponsel digeser keluar jangkauan.

### 07 · Empat, rival yang sehat

> Keempat, cari rival yang sehat. Ngalahin diri sendiri yang kemarin itu bagus, tapi standarnya gampang ditawar pas lagi males. Buku Top Dog nunjukin, punya rival bikin performa naik, karena ada patokan yang nyata. Cari satu orang di circle yang levelnya mirip, terus belajar barengan.

Visual: kartu nomor 4. Target "diriku kemarin" dengan label "gampang ditawar" yang goyah. Dua orang setara di garis start, dua bar progres naik bersaing.

### 08 · Lima, ingat ulang

> Kelima, ingat ulang, jangan baca ulang. Baca ulang bikin materi berasa familiar, dan familiar itu gampang dikira udah paham. Buku Make It Stick nyaranin tiga cara. Uji diri sendiri tanpa liat catatan. Kasih jeda beberapa hari sebelum ngulang. Dan jelasin pakai kata-kata sendiri.

Visual: kartu nomor 5. Buku dengan stabilo dicoret, lawannya kartu flashcard. Tiga cara ditumpuk vertikal.. Uji diri / Kasih jeda / Jelasin sendiri, dengan ikon kalender untuk jeda.

### 09 · Enam, catat progres

> Keenam, catat progresnya, sekecil apa pun. Banyak yang berhenti belajar bukan karena susah, tapi karena ngerasa jalan di tempat. Tiap centang di habit tracker itu bukti kecil kalo kita maju. Dan bukti itu yang bikin pengin lanjut ke centang berikutnya.

Visual: kartu nomor 6. Kalender/habit tracker, kotak-kotak dicentang satu per satu (suara ui-action-complete). Di atasnya garis dopamin kecil naik sedikit tiap centang.

### 10 · Penutup

> Jadi, kalo belajar masih berasa berat, mungkin bukan kitanya yang malas. Desain kebiasaannya aja yang belum pas. Menurut saya, skill paling mahal buat pelaku usaha itu kemampuan belajar hal baru dengan cepat. Dari enam tadi, mana yang paling perlu kamu coba duluan? Tulis nomornya di komentar. Sampai jumpa di video berikutnya.

Visual: keenam kartu mengecil jadi checklist vertikal 1–6. Kalimat "bukan malas.. desainnya belum pas" diketik. Kartu "Mana yang mau dicoba duluan? Tulis nomornya". Foto Vatih + "Sampai jumpa di video berikutnya."

## Cover

- [x] `cover.png` 1080×1920 (`python tools/cover.py`), kicker GROWTH MINDSET, judul "Bikin otak KETAGIHAN belajar.", garis dopamin scroll vs belajar + stiker ponsel dan buku. Dicek di crop grid.

![cover](cover.png)

## Catatan

Aset khusus episode ini ada di `assets/`. Aset seri ada di `../../assets/`.
