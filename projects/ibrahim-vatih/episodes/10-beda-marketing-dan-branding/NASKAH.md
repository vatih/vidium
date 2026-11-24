# Iklan, Promosi, Branding, Bedanya Apa?

- **Seri:** Ibrahim Vatih
- **Rubrik:** Markethink
- **Format:** Reels 9:16 (1080×1920)
- **Dibuat:** 2026-11-13
- **Status:** v1 dirender: `renders/beda-marketing-dan-branding-v1.mp4` (2:59, 1080×1920, 30 fps)
- **Durasi:** 2:58 di 1,2x (VO)

## Alur (centang tiap langkah)

- [x] 1. Naskah voiceover di-ACC pengguna
- [x] 2. Voiceover dibuat dan dicek (`vo-preview.mp3`)
- [x] 3. Animasi + cover di-ACC pengguna di preview Studio
- [x] 4. Render MP4

## Tujuan episode

Penonton bisa membedakan enam istilah yang sering dicampur: **iklan** (barangnya), **promosi** (kegiatan menyebarkan iklan), **publisitas** (orang lain cerita tentang kita dengan sukarela), **PR** (kita menjelaskan ke publik), **selling** (membujuk di titik bayar), dan **marketing** (seluruh rangkaian itu kalo direncanakan). Lalu pulang dengan satu pegangan: **brand tinggal di kepala pembeli**, dibentuk oleh pengalaman, bukan oleh omongan kita.

## Sumber dan catatan

- Inspirasi: video MALAKA "15 Menit Auto Paham Marketing & Branding" (Pandji Pragiwaksono), https://www.youtube.com/watch?v=BIUsx6GbnB8. Di video itu dipakai analogi sirkus yang umum beredar dan tidak jelas siapa pencetusnya.
- Naskah ini **tidak menyalin** versi sirkusnya. Ceritanya diganti jadi kedai kopi baru di kompleks, contoh tiap istilah dibuat ulang (latte art gratis untuk publisitas, pertanyaan soal gula untuk PR, paket di kasir untuk selling), supaya lebih dekat dengan penonton pelaku usaha.
- Tidak ada klaim angka atau fakta yang perlu dicek. Nama kedai, logo, dan harga di visual dibuat fiktif.

## Gaya visual

Motif Markethink, yaitu "yang dikerjakan brand" vs "yang nempel di kepala pembeli". Satu kedai kopi flat 2D jadi panggung tetap. Tiap istilah yang dijelaskan jadi chip yang ditumpuk vertikal di sisi kiri (Iklan / Promosi / Publisitas / PR / Selling), lalu di blok 07 satu kurung besar menyatukan semuanya dengan label "Marketing". Mulai blok 08 kamera pindah ke "kepala pembeli" (gelembung pikiran) untuk bagian branding.

## Catatan produksi

- Mesin animasi: `tools/board.py` (diambil dari ep 09, satu kanvas + satu kamera) dan `tools/build.py` (isi tiap blok). Jalannya: kartu P1–P6 berjajar zig-zag disambung jalan sampai lingkaran "Pembeli"; blok 07 kamera mundur dan kurung tangan MARKETING tergambar; P8 branding di luar jalan; zoom-through ke kepala pembeli (P9).
- VO: "PR" dibaca "pi-ar". Teks untuk ElevenLabs ada di `tools/lines_tts.json` (PR diganti pi-ar), `tools/lines.json` tetap menulis "PR".

## Naskah

Satu blok = satu potong VO (`tools/lines.json`).

### 01 · Hook

> Udah keluar duit buat iklan, tapi orang tetep ngga inget nama usahamu? Bisa jadi, yang dikerjain baru iklan, belum branding. Iklan, promosi, publisitas, PR, jualan, branding. Sering dianggap sama, padahal beda-beda. Biar gampang, kita pake satu cerita.

Visual: label MARKETHINK 1–2 detik. Koin mengalir masuk ke ponsel berisi iklan, lalu seorang pembeli lewat dengan gelembung pikiran kosong berisi "?". Enam chip istilah berjatuhan acak, bertumpuk berantakan.

### 02 · Iklan

> Bayangin ada kedai kopi baru, mau buka tanggal satu bulan depan. Pemiliknya bikin poster. Nama kedai, tanggal buka, menu, harga, promo minggu pertama. Poster ini namanya iklan. Bentuknya bisa macem-macem, poster, video, banner digital. Tapi intinya, iklan itu barangnya.

Visual: kedai kopi fiktif muncul. Poster dibangun baris demi baris (nama, tanggal, menu, harga). Chip "Iklan" masuk ke tumpukan kiri, dengan sublabel "barangnya".

### 03 · Promosi

> Tapi poster yang disimpen di laci, ngga ada yang liat. Jadi posternya dipasang di gerbang kompleks, dititip ke warung sebelah, dan di-boost di Instagram. Kegiatan nyebarin iklan ini, namanya promosi. Iklan itu barangnya, promosi itu kegiatan nyebarinnya.

Visual: poster keluar dari laci, lalu terbang ke tiga tempat (gerbang, warung, ponsel) dengan panah build-up. Chip "Promosi" + sublabel "kegiatan nyebarinnya".

### 04 · Publisitas

> Di hari pembukaan, baristanya bikin latte art wajah pelanggan, gratis. Orang pada foto, posting di story, akun kuliner ikut bahas. Itu namanya publisitas. Orang lain yang cerita tentang kita, dengan sukarela, tanpa dibayar.

Visual: cangkir latte art wajah, ikon kamera, lalu story-story bermunculan menyebar keluar dari kedai. Chip "Publisitas" + sublabel "orang lain yang cerita".

### 05 · PR

> Karena rame, muncul pertanyaan. "Ini pake gula asli ngga sih?" "Katanya antrinya sampai sejam?" Pemiliknya lalu jelasin lewat akun resmi, dateng ke podcast lokal, ngobrol sama media. Kegiatan menjelaskan ke publik atas nama usaha, itu namanya public relations, atau PR.

Visual: dua bubble pertanyaan melayang di atas kedai. Pemilik dengan mikrofon, bubble jawaban menutup bubble pertanyaan. Chip "PR" + sublabel "kita yang jelasin".

### 06 · Selling

> Orang dateng, antri di kasir. "Kopi susunya dua puluh ribu, Kak. Tapi kalo ambil dua, cuma tiga puluh lima ribu. Tambah lima ribu lagi, dapet roti bakar." Bujukan di titik bayar kayak gini, namanya selling. Jualan.

Visual: meja kasir, papan harga berganti (Rp20 rb → 2 cup Rp35 rb → + roti bakar Rp40 rb), suara key-press tiap harga. Chip "Selling" + sublabel "bujukan di kasir".

### 07 · Marketing

> Nah, semua rangkaian ini. Dari bikin produk, iklan, promosi, publisitas, PR, sampai jualan di kasir. Kalo direncanain dari awal sampai akhir, itu namanya marketing. Jadi marketing itu bukan satu kegiatan. Tapi seluruh perjalanan, biar produk kita sampai ke tangan pembeli.

Visual: tumpukan chip kiri lengkap (ditambah "Produk" di paling atas), lalu kurung tangan tergambar menyatukan semuanya dengan label "Marketing" diketik. Garis perjalanan putus-putus dari kedai ke tangan pembeli.

### 08 · Branding

> Terus branding apa? Bayangin di jalan yang sama ada tiga kedai kopi. Kopinya mirip, harganya mirip. Kenapa orang milih yang satu? Karena tiap kedai nempel di kepala orang dengan kesan beda. Yang satu dikenal cepet dan rapi. Yang satu enak buat nongkrong sampai malem. Yang satu paling murah. Kesan yang nempel itu, itu brand.

Visual: kamera geser, tiga kedai berjajar. Di atas kepala satu pembeli muncul gelembung pikiran berisi tiga kesan, ditumpuk vertikal.. Cepet dan rapi / Nongkrong sampai malem / Paling murah.

### 09 · Brand tinggal di kepala

> Dan ini yang paling penting. Brand itu ngga tinggal di logo. Ngga di poster, ngga di caption. Brand tinggal di kepala pembeli. Kedainya boleh bilang "pelayanan cepat". Tapi kalo tiap dateng nunggunya setengah jam, yang nempel ya "kedai yang lama". Yang diinget orang itu bukan yang kita omongin, tapi yang mereka alamin.

Visual: logo, poster, caption dicoret satu per satu; panah menunjuk ke kepala pembeli. Dua sisi dikontraskan.. "yang kita omongin" (spanduk "Pelayanan cepat") vs "yang mereka alamin" (jam dinding berputar 30 menit). Gelembung pikiran berubah jadi "kedai yang lama".

### 10 · Cek bisnismu

> Coba cek bisnismu. Kalo pembelimu ditanya, satu kata tentang usahamu, jawabannya apa? Dan kata itu, udah sama belum, sama yang pengin kamu tanam?

Visual: kartu dua baris ditumpuk vertikal.. "Kata dari pembeli" / "Kata yang kamu mau", dengan tanda "=" yang berkedip ragu.

### 11 · Penutup

> Menurut saya, iklan bisa dibeli, promosi bisa dikejar. Tapi brand cuma bisa dibangun, dari pengalaman yang konsisten. Kamu pengin usahamu diinget sebagai apa? Tulis di komentar ya. Semoga bermanfaat.

Visual: tiga baris diketik bertumpuk.. "Iklan bisa dibeli" / "Promosi bisa dikejar" / "Brand dibangun..", lalu CTA komentar.

## Cover

- [x] `cover.png` 1080×1920 (dibuat dengan `python tools/cover.py`), kicker MARKETHINK, judul "Pasang iklan itu bukan BRANDING.", ilustrasi ponsel iklan ≠ kedai di kepala pembeli. Dicek di crop grid (`cover/grid-crop.png`).

![cover](cover.png)

## Catatan

Aset khusus episode ini ada di `assets/`. Aset seri ada di `../../assets/`.
