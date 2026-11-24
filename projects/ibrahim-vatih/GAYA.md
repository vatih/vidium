# Gaya visual & audio: Ibrahim Vatih

Diambil dari episode 01 dan gaya carousel @vatih.

## Warna

| Peran | Hex |
|---|---|
| Latar terang (krem) | `#f3ead2` |
| Teks gelap | `#2b2118` |
| Latar gelap | `#10131c` |
| Aksen oranye | `#d4560a` / `#ff7a1a` |
| Aksen kuning | `#ffc83d` |

## Huruf

- Judul: Rubik (`assets/fonts/rubik.woff2`)
- Teks/caption: Open Sans (`assets/fonts/open-sans.woff2`)

## Visual

Sejak episode 02: **2D flat** (garis tebal 6 px, krem/oranye/kuning, pola kotak-kotak di kartu). Potongan gambar siap pakai di `episodes/02-bisnis-ngga-harus-besar/tools/art.py`.

Episode 01 (lama): 
Ilustrasi 3D satu kota bersama (Kenney CC0, `library/3d/kenney/`): orang, mobil, billboard, tumpukan koin, peti. Setiap scene berisi properti, gerak kamera, dan overlay HTML-nya sendiri. Modul dunia 3D: `episodes/01-distribusi-mendekat/assets/js/world3d.js`, dipakai ulang untuk episode baru.

**Foto & gambar dari web (sejak episode 11):** boleh memakai foto atau gambar hasil pencarian Google/web supaya animasi lebih hidup. Pengguna menerima risiko klaim/takedown yang kecil. Objek dijadikan stiker potongan (latar dihapus dengan `library/tools/cutout.py`, garis tepi putih) dan ditempel di atas ilustrasi 2D flat; sampul buku tetap persegi dengan bayangan. Hindari wajah orang sungguhan sebagai subjek utama dan logo pihak ketiga sebagai hiasan. Sumber tiap gambar dicatat di `assets/SUMBER.md` episode.

**Margin:** semua kotak teks (label, chip judul, tag) harus berada di dalam margin samping 90 px. Jangan sampai menempel ke tepi kanan. Judul yang panjang dibiarkan turun baris di dalam kotak (`max-width`), bukan melebar (temuan episode 04).

**Tanpa titik dua (:) di teks layar:** judul, label, dan tag tidak memakai ":". Kalimat yang menggantung pakai dua titik "..", misalnya "Yang berhak cuma satu.." (bukan "cuma satu:"). Label daftar ditulis tanpa ":", misalnya "Offset dua sisi sekaligus" (bukan "Offset: dua sisi sekaligus"). Permintaan pengguna, episode 06. **Pengecualian:** label sumber ditulis "**Sumber:** nama media", dengan kata "Sumber:" dicetak tebal (permintaan pengguna, episode 08).

**Tumpukan label:** tiga label atau lebih yang muncul berurutan disusun vertikal (atas ke bawah, di tengah), bukan berjajar horizontal yang bisa bertabrakan (temuan episode 06).

**Keterbacaan teks:** teks yang menimpa latar berwarna atau ilustrasi (air, gambar, warna terang) wajib diberi stroke gelap: `-webkit-text-stroke: 12px #2b2118; paint-order: stroke fill;`, atau diletakkan di pill/kartu. Teks putih tanpa stroke di atas biru muda tidak terbaca (temuan episode 03).

## Rubrik

Daftar rubrik, wilayah, nada, dan polanya ada di PROJECT.md → Rubrik. Di sini hanya ciri visualnya.

- **Label rubrik** muncul di cover (sebagai kicker) dan di 1–2 detik pertama video. Tanpa titik dua, misalnya "BEDAH STRATEGI", bukan "Rubrik: Bedah Strategi".
- **Warna aksen per rubrik:** belum ditentukan. Ditetapkan bersama pengguna saat episode pertama tiap rubrik dibuat (atau saat cover lama diperbarui), lalu dicatat di tabel ini.
- Gaya 2D flat, font, SFX, tempo, dan pola penutup ("Menurut saya ..." lalu kalimat pamit yang bervariasi) sama di semua rubrik.

| Rubrik | Motif visual | Warna aksen |
|---|---|---|
| Bedah Strategi | Diagram mekanisme: alur, panah, timbangan trade-off | belum |
| Markethink | Perbandingan: peta posisi pasar, "yang dilihat konsumen" vs "yang dipikirkan brand" | belum |
| Nekonomi | Angka besar dan counter, uang/koin yang terpecah, bar yang menyusut | belum |
| Buku Seru | Sampul buku di detik pertama, kartu ide bernomor | belum |
| Growth Mindset | Dua cara pandang dikontraskan (mindset lama vs baru), motif kunci/gembok yang terbuka | belum |
| Selancar | Frame browser, kolom Google yang diketik huruf demi huruf (pakai `typing.mp3`), hasil pencarian, cuplikan halaman, URL di-zoom. Sumber disebut di layar | belum |

## Gerak & transisi

Kamera bergerak pelan di antara titik-titik kota; pin dan label HTML menempel di objek 3D.

### Detail animasi (berlaku sejak episode 08, permintaan pengguna)

Animasinya harus detail, jadi tidak ada elemen yang muncul utuh sekaligus kalau elemen itu bisa "dibangun" di depan penonton.

- **Panah tergambar bertahap.** Kalau ada beberapa panah, panahnya muncul satu per satu. Tiap panah putus-putus tumbuh dash demi dash sampai mata panahnya, lalu kartu yang ditunjuk baru muncul. Caranya pakai `clip-path` dengan `steps(n)`, satu langkah per dash. Jangan pakai `scaleX`.
- **Grafik garis ditelusuri.** Garis naik-turun tergambar titik demi titik dari kiri ke kanan mengikuti setiap belokan (`stroke-dashoffset`). Jangan sekadar melebar atau slide ke kanan. Kalau ada dua garis, mulainya selisih sedikit. Garis anjlok boleh dipercepat di bagian menukik (`power1.in`).
- **Efek ketik per huruf.** Teks dipecah per karakter (`<span class="ch">`) lalu dimunculkan bergiliran. Durasinya maksimal ±1 detik per teks, supaya tidak tertinggal dari VO, dan disertai `typing-cut.mp3`.
  - **Yang diketik:** judul kartu, judul halaman/berita, judul penutup, dan label atau tag pendek.
  - **Label berkotak:** kotaknya muncul dulu (fade cepat), baru teksnya terketik.
  - **Kartu fakta dan chip:** tetap pakai pop, supaya gerakannya bervariasi dan tidak semuanya mengetik.
- **Ruang dibuat teranimasi.** Kalau elemen baru butuh tempat, elemen lama digeser atau dikecilkan dengan gerakan mulus tepat sebelum elemen baru muncul, dan panahnya ikut bergeser. Contohnya episode 08: tiga kartu naik dan mengecil sebelum stempel Tempo.
- **Kamera diam total saat menahan di kartu.** Tidak ada push-in atau zoom pelan saat kamera berhenti. Gerakan sub-piksel membuat teks dan garis terlihat bergetar (temuan episode 08).
- **Stempel atau vonis tidak boleh ambigu terhadap VO.** Pasang tepat di kata yang dimaksud, dan jangan di kata yang sama yang muncul di kalimat lain (misalnya "boleh" di "ngga boleh"). Kalau kesimpulannya bersyarat, tampilkan sebagai satu stempel dua tahap, misalnya "Boleh," lalu "belum tentu aman".

### Latar & pemisah

- **Grafik tanpa kotak putih.** Grafik garis, grafik "anjlok", dan teks pendampingnya diletakkan langsung di atas latar kartu, tanpa kotak putih atau bingkai. Kotak hanya untuk label, chip, dan kartu fakta yang memang perlu dipisahkan.
- **Baris keterangan berikon** (misalnya ikon bank dan teks) cukup ikon dan teks saja, tanpa kotak, kalau sudah ada label berkotak di atasnya. Beri jarak yang jelas supaya keduanya tidak menempel.
- **Pemisah dua bagian dalam satu kartu** memakai garis putus-putus bergaya tulisan tangan: sedikit berkelok, tinta gelap 55%, tebal 6 px, dash `28 20`. Garisnya tergambar dari atas ke bawah sebelum bagian keduanya muncul.
- **Label sumber** ditulis "**Sumber:** Kompas, Kontan" (kata "Sumber:" tebal). Labelnya di pojok kartu dan tidak boleh tertutup elemen apa pun. Beri jarak dari stempel atau label di dekatnya, dan beri latar krem tipis sebagai pengaman.

## Musik & SFX

- Musik latar: belum ada (`assets/music/`)
- **Wajib ada di setiap video @vatih:** suara **mengetik** (`typing.mp3`, dipotong ±0,6 dtk) setiap judul atau kalimat besar muncul di layar, dan **tekan tombol** (`key-press.mp3`) setiap chip, label, tag, tombol, atau poin daftar muncul.
- **Jangan pakai riser dan glitch-2** (pengguna tidak suka, 2026-11-09). File-nya sudah dihapus dari `library/sfx` dan aset seri. Untuk transisi titik balik cukup hening sesaat atau whoosh.
- **Jangan pakai impact-bass** (impact-bass-1/2). Menurut pengguna tidak cocok untuk seri ini. Untuk penekanan, pakai key-press yang lebih keras, glitch pendek, atau hening sesaat.
- SFX lain yang dipakai: whoosh / whoosh-short (perpindahan), whoosh-cinematic (perpindahan besar), hening sesaat sebelum kalimat titik balik, pop (pin/ikon muncul), glitch-1 pendek (membongkar anggapan keliru), error (salah/kurang), sparkle, chime ("aha"/jawaban), click + ping (rana kamera untuk kartu "screenshot ini"), notification (ajakan komentar).
- SFX tambahan dari pengguna: **ui-action-complete** (selesai/berhasil, misalnya centang, checklist terisi, poin rampung) dan **cha-ching** (uang/omzet/harga/value naik). Untuk cha-ching pakai `cha-ching-cut.mp3` (1,8 dtk, langsung berbunyi); file aslinya 4,7 dtk dengan hening 0,2 dtk di awal.
- SFX bawaan dari Pixabay (boleh komersial, tanpa atribusi): `assets/sfx/` dan `library/sfx/`. Lisensi dua SFX dari pengguna (ui-action-complete, cha-ching) belum dicatat, lihat `library/SUMBER.md`.

## Voiceover & tempo

- **Suara:** ElevenLabs, voice clone "Ibrahim Vatih" (id `FtKpdaL6roCVsnVEJ0SZ`), speed di ElevenLabs tetap **1.0**.
- **Dipecah per paragraf/scene**, bukan per kalimat (keputusan 2026-11-09). Satu entri di `tools/lines.json` = satu paragraf atau satu gagasan utuh (±40–70 kata). Naskah ±2 menit jadi sekitar 7–12 potong. Alasannya: intonasi mengalir natural dalam satu gagasan, dan revisi tetap cukup generate ulang satu paragraf, tidak semuanya.
- Setiap potong dikirim dengan `previous_text` / `next_text` supaya intonasi antar-potong nyambung. Jeda yang disengaja (hening sebelum titik balik, kartu screenshot) diatur di antara potong lewat `GAP` di `assemble.py`.
- **Tempo 1,2x dibuat dengan ffmpeg `atempo`** (nada tetap) di `tools/assemble.py`, **bukan** dengan setting speed ElevenLabs. Alasannya: ElevenLabs menghitung kredit per karakter teks, jadi speed tidak menghemat kredit, dan mengubah tempo lewat ElevenLabs berarti generate ulang semuanya. Lewat ffmpeg, mengganti tempo itu instan dan gratis. 1,5x dan 1,3x pernah dicoba dan terlalu cepat.
- Semua animasi ikut 1,2x (`ANIM` di `build.py`). SFX tidak ikut dipercepat, hanya waktunya yang mengikuti kata.
- **Hemat kredit:** kunci naskah dulu (pengguna review) baru generate VO; generate ulang hanya potong yang berubah; ganti kata yang rawan salah ucap sejak di naskah.
- **Cek setiap potong** dengan `tools/transcribe.py` (faster-whisper). Kata bahasa Jawa seperti "mbok ya" sering terbaca salah oleh transkrip walau ucapannya benar.
- Gaya bahasa naskah: skill `gaya-menulis-vatih`. Tulis **"udah"**, bukan "sudah"; "kalo", bukan "kalau".

## Caption

**Tanpa subtitle/caption** di video @vatih (permintaan pengguna 2026-11-09). Teks besar di layar sudah cukup. Di `build.py`: `CAPTIONS = False`.

## Cover (wajib di setiap episode)

- Setiap episode **wajib punya `cover.png`** (1080×1920) di root folder episodenya, dibuat dengan `tools/cover.py` (sumber HTML ada di `cover/cover.html`).
- Semua elemen penting harus berada di **pita tengah 1080×1350 (y 285–1635)**, karena bagian itu yang tampil di grid profil IG.
- Isi cover: kicker kecil huruf kapital berwarna oranye, judul Rubik 800 dengan satu kata kunci sangat besar (Rubik 900, oranye), ilustrasi 2D dari episode itu, dan pola kotak-kotak.
- **Tanpa nama, foto, atau identitas Ibrahim Vatih di cover video** (permintaan pengguna 2026-11-09). Aturan footer wajib di skill carousel-vatih hanya berlaku untuk carousel, tidak untuk cover Reels.
- Font: Rubik untuk judul, Open Sans untuk teks kecil (`assets/fonts/open-sans.woff2`, OFL).
- Untuk variasi antar-episode, susunan cover boleh meminjam jenis C1–C6 dari skill carousel-vatih, tetap tanpa identitas.

## Pembuka & penutup tetap

Penutup: foto Ibrahim Vatih (`assets/images/vatih-foto.jpg`) + kalimat pamit yang diucapkan di VO. Kalimatnya tidak harus "Semoga bermanfaat"; bisa juga "Sampai jumpa di video berikutnya" atau "Terima kasih", dan ajakan komentar tidak wajib (PROJECT.md → Penutup).
