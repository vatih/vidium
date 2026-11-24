# Jangan Takut Jelek

- **Seri:** Ibrahim Vatih
- **Rubrik:** Growth Mindset
- **Format:** Reels 9:16 (1080×1920)
- **Dibuat:** 2026-11-13
- **Status:** v1 dirender: `renders/jangan-takut-jelek-v1.mp4` (2:46, 1080×1920, 30 fps)
- **Durasi:** 2:46 di 1,2x (VO)
- **Sumber ide:** video "Jangan TAKUT JELEK Saat Bertumbuh | Jangan Biarkan Omongan ORANG MERUSAK BAHAGIAMU - Raditya Dika" (Rintik Obrolan, YouTube va2miN-GjyI, 25:31). Transkrip ada di `sumber/transkrip-youtube.txt`. Yang dipakai: jangan takut jelek (9:18–9:43), stand-up itu keterampilan seperti menjahit (6:29–6:53), ketakutan tanda kesempatan tumbuh (19:20–19:52), cerita Malam Minggu Miko dan "apa hal terburuk kalo gagal" (19:53–21:57), Aristo "nanti kita perbaiki" (22:00–22:23), respon ke kritik dan minta ditunjukin yang ngga lucu (22:54–25:15), tabungan premis (8:50–9:00). Cerita keluarga, anak, dan blog tidak dipakai.

## Alur (centang tiap langkah)

- [x] 1. Naskah voiceover di-ACC pengguna
- [x] 2. Voiceover dibuat dan dicek (`vo-preview.mp3`)
- [x] 3. Animasi + cover di-ACC pengguna di preview Studio
- [x] 4. Render MP4

## Tujuan episode

Penonton berhenti menunda karena takut hasil pertamanya jelek. Mereka paham bahwa versi pertama memang tugasnya jelek, rasa takut itu tanda ada ruang tumbuh, dan kritik bisa dicari, bukan dihindari. Pulang membawa empat langkah: rilis versi satu, tanya "hal terburuknya apa", cari satu orang yang berani bilang jelek, dan nabung ide tiap hari.

## Pola Growth Mindset

Anggapan umum (01) → kenapa menjebak (02–03) → cara pandang yang tepat (04–07) → cara mempraktikkannya (08) → penutup "Menurut saya ..." (09). Nada normatif. "Saya" hanya ada di penutup. Raditya Dika dipakai sebagai contoh, bukan cerita pribadi Vatih.

## Catatan fakta

- **Latihan pertama pasti jelek** (9:18–9:43): Radit bilang tiap bikin materi baru, latihan pertamanya pasti jelek, dan dia menikmatinya sambil mencari "jeleknya di sini".
- **Menjahit** (6:29–6:53): stand-up itu keterampilan seperti menjahit. Cara jadi stand-up comedian: naik panggung.
- **Ketakutan = tanda tumbuh** (19:32–19:52).
- **Malam Minggu Miko** (19:53–21:12): belum pernah nge-direct, bukan lulusan film. Dibeli Kompas TV, di hari pertama syuting dikasih kru beneran. Waktu asisten sutradara nanya mau ambil master shot dulu atau yang lain, dia pamit ke WC buat googling istilahnya. Di naskah ditulis "stasiun TV" tanpa nama, cukup.
- **Hal terburuk** (21:45–21:57): "paling ngga dapat kerjaan lagi."
- **Aristo** (22:00–22:23): guru nulisnya, Aristo, selalu bilang hasil pertama pasti biasa aja, nanti diperbaiki di putaran kedua. Di naskah cukup "guru nulisnya".
- **Kritik** (22:54–25:15): respon terhadap omongan orang itu kita yang nentuin. Dia minta karyawan baru menandai bagian materi yang ngga lucu.
- **Tabungan premis** (8:50–9:00): nulisnya cepat karena tiap hari nulis, jadi tabungan premisnya banyak.
- Tidak ada angka statistik. Contoh warung, konten, dan menu cuma ilustrasi.

## Catatan VO

- "stand-up" dicek pengucapannya. Cadangannya "sten-ap" di `tools/lines_tts.json`.
- "master shot" dibaca bahasa Inggris. Cadangannya "master syot".
- "draft" tidak dipakai, diganti "versi pertama" supaya aman dibaca TTS.
- "Malam Minggu Miko" dicek setelah generate.

## Gaya visual

Motif Growth Mindset, yaitu dua cara pandang yang dikontraskan. Benang merahnya **tumpukan kertas versi** (V1, V2, V3...). V1 penuh coretan merah, tiap versi berikutnya makin rapi. Tumpukan ini muncul di hook, tumbuh pelan sepanjang video, dan di penutup jadi tangga yang dinaiki. Kontras kedua: **dua jalur respon** ke kritik (sedih vs perbaiki) yang ditelusuri seperti percabangan jalan.

Stiker potongan dari foto web: mesin jahit, mikrofon panggung, kamera film/clapperboard, pintu WC, celengan. Tidak ada foto wajah Raditya Dika. Namanya cukup sebagai teks dengan label "di sebuah obrolan podcast". Label ditumpuk vertikal, tanpa titik dua.

## Naskah

Satu blok = satu potong VO (`tools/lines.json`).

### 01 · Hook, anggapan umum

> Banyak yang ngga jadi mulai, bukan karena ngga bisa. Tapi karena takut hasilnya jelek. Yang udah pernah berhasil pun sama. Takut karya berikutnya ngga sebagus yang kemarin. Akhirnya ditunda, dipoles terus, nunggu sempurna. Padahal, orang yang karyanya udah dikenal banyak orang punya prinsip yang kebalikannya. Jangan takut jelek.

Visual: label GROWTH MINDSET 1–2 detik. Satu kertas kosong dengan kursor berkedip, label "nanti aja", "belum sempurna" ditumpuk vertikal lalu bertambah debu/jam. Kalimat "jangan takut jelek" diketik besar di tengah.

### 02 · Versi pertama memang tugasnya jelek

> Raditya Dika pernah cerita di sebuah obrolan podcast. Tiap bikin materi stand-up baru, dia udah tahu latihan pertamanya pasti jelek. Jadi dia ngga panik. Dia malah nikmatin, sambil nyari jeleknya di mana. Guru nulisnya dulu juga selalu bilang, hasil pertama pasti biasa aja, nanti kita perbaiki di putaran kedua.

Visual: kartu teks "Raditya Dika, di sebuah obrolan podcast" + stiker mikrofon panggung. Kertas V1 muncul penuh coretan merah, tiga lingkaran merah dengan label "jeleknya di sini". Panah ke kertas V2 yang lebih rapi, label "putaran kedua".

### 03 · Kenapa takut jelek menjebak

> Masalahnya, skill itu kayak menjahit. Makin sering dilakuin, makin terampil. Ngga ada orang yang jago jahit dari tusukan pertama. Kalo kita nunggu bagus dulu baru mulai, kita ngga pernah dapet jam terbangnya. Cara jadi komika itu ya naik panggung. Cara bikin produk bagus ya bikin produk jelek dulu.

Visual: stiker mesin jahit, garis jahitan ditelusuri dari zig-zag berantakan jadi lurus rapi. Penghitung "jam terbang" naik. Lingkaran setan: "nunggu bagus" → "ngga mulai" → "ngga latihan" → kembali ke "nunggu bagus", lalu diputus.

### 04 · Takut itu tanda ada ruang tumbuh

> Terus gimana sama rasa takutnya? Rasa takut itu justru tanda kita lagi ada di wilayah baru. Kalo semuanya udah gampang, artinya ngga ada yang lagi kita pelajari. Jadi takut itu bukan sinyal buat berhenti. Itu energi, karena ada tantangan yang lagi kita hadapi.

Visual: dua lingkaran, "zona gampang" kecil di tengah dan "wilayah baru" di luarnya. Ikon detak jantung/kilat di pinggir lingkaran luar dengan label "takut = tanda tumbuh". Panah "berhenti" dicoret, diganti "energi".

### 05 · Tanya hal terburuknya

> Ada satu pertanyaan yang bikin takut itu jadi kecil. Apa hal terburuk kalo ini gagal? Waktu pertama bikin serial Malam Minggu Miko, Radit belum pernah nyutradarain apa pun. Di hari pertama syuting, ditanya mau ambil master shot dulu atau ngga, dia pamit ke WC buat googling istilahnya. Hal terburuknya? Paling ngga dapet kerjaan lagi. Ternyata ngga semenakutkan itu.

Visual: gelembung tanya besar "apa hal terburuk kalo gagal?". Stiker clapperboard, label "belum pernah nyutradarain". Stiker pintu WC dengan kotak pencarian yang diketik "master shot itu apa". Monster bayangan besar mengecil jadi ikon kecil "ngga dapet kerjaan lagi".

### 06 · Respon ke kritik, kita yang milih

> Terus kalo karyanya udah keluar dan dibilang jelek? Omongan orang ngga bisa kita atur. Tapi responnya, kita yang nentuin. Bisa sedih dan mikir kita emang ngga bakat. Atau bisa seneng, karena ada yang ngasih tahu, dan kita masih punya kesempatan bikin yang lebih bagus.

Visual: kertas V1 menerima gelembung komentar "jelek banget". Jalan bercabang ditelusuri: kiri ke awan mendung "ngga bakat", kanan ke kertas V2 "kesempatan bikin lebih bagus". Kursor memilih jalur kanan.

### 07 · Cari kritiknya

> Bahkan, kritik bisa dicari. Radit pernah nyuruh karyawan barunya baca materi stand-up dia, tugasnya cuma satu. Tandain bagian yang ngga lucu. Karyawannya sungkan. Dia bilang, justru itu alasan lo ada di sini. Kalo kita cuma ngumpulin pujian, kita bakal di situ-situ aja.

Visual: kertas materi dengan stabilo kuning, tangan menandai baris "ngga lucu". Label "sungkan" dengan ikon keringat. Dua timbangan: tumpukan "pujian" (stagnan, garis datar) vs "kritik" (garis naik).

### 08 · Cara mempraktikkannya

> Buat pelaku usaha, praktiknya bisa dimulai dari empat hal. Satu, rilis versi satu. Menu baru, konten, atau produk, keluarin dulu dalam bentuk kecil. Dua, sebelum mulai, tanya hal terburuknya apa. Tiga, cari satu orang yang berani bilang jelek, terus dengerin. Empat, nabung ide tiap hari. Radit bisa nulis cepat karena tiap hari nulis, jadi tabungan idenya udah numpuk waktu dibutuhin.

Visual: empat kartu bernomor ditumpuk vertikal, muncul satu per satu (key-press): 1 Rilis versi satu (stiker kertas V1 dengan cap "rilis"), 2 Tanya hal terburuk (ikon monster kecil), 3 Cari yang berani bilang jelek (stabilo), 4 Nabung ide tiap hari (stiker celengan, kertas kecil masuk tiap hari).

### 09 · Penutup

> Menurut saya, karya yang bagus itu bukan yang langsung jadi. Tapi yang berani jelek duluan, terus diperbaiki berkali-kali. Jadi, versi satu apa yang udah lama kamu tunda? Semoga bermanfaat.

Visual: kamera mundur, tumpukan V1, V2, V3, V4 tersusun jadi tangga dan satu figur menaikinya. Kalimat "berani jelek duluan" diketik. Kartu "versi satu apa yang udah lama kamu tunda?". Foto Vatih + "Semoga bermanfaat."

## Cover

- [x] `cover.png` 1080×1920 (`python tools/cover.py`), kicker GROWTH MINDSET, judul "Jangan takut JELEK.", kertas V1 penuh coretan merah di depan tumpukan V2–V3 yang makin rapi. Dicek di crop grid.

## Catatan

Aset khusus episode ini ada di `assets/`. Aset seri ada di `../../assets/`.
