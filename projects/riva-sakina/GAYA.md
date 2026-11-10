# Gaya visual & audio: Riva Sakina

**Iluminasi manuskrip.** Setiap video terasa seperti membuka kitab tarikh tua yang hidup: perkamen, tinta, emas, lapis lazuli, ornamen geometri Islam, dan ilustrasi bergaya miniatur Persia/Utsmani yang bergerak berlapis.

Sengaja berbeda dari dua seri lain:

| | Ibrahim Vatih | Lady Gambit | **Riva Sakina** |
|---|---|---|---|
| Visual | 2D flat, garis tebal 6 px, pola kotak-kotak | Papan catur 2D datar & diam | Manuskrip berlapis, tekstur kertas, garis tinta halus |
| Warna | Krem, oranye, kuning | Pastel (rose, lavender, dst.) | Perkamen, tinta, emas, lapis lazuli, merah cinnabar |
| Huruf | Rubik + Open Sans | Bitter + Work Sans + DM Mono | Cormorant Garamond + Lora + Amiri |
| Gerak | Pop cepat, kinetik | Bidak + panah | Parallax pelan, tinta menyebar, ornamen tergambar sendiri |
| SFX khas | Mengetik + tekan tombol | Suara bidak | Kertas, pena bulu, tinta, ambience |
| Rasio | 9:16 | 9:16 | **16:9** |

🔴 Jangan memakai SFX mengetik/key-press, pola kotak-kotak, garis tebal flat, atau font Rubik di seri ini: itu ciri @vatih.

## Warna

| Peran | Hex |
|---|---|
| Perkamen (latar utama) | `#EADBB8` |
| Perkamen tua (pinggir/vignette) | `#C9B48A` |
| Tinta (teks, garis) | `#2A1E14` |
| Emas (ornamen, aksen judul) | `#C9A14A` |
| Emas terang (kilau) | `#F1D38A` |
| Lapis lazuli (langit, aksen dingin) | `#1F3A6B` |
| Merah cinnabar (penekanan, tanggal) | `#A8321E` |
| Hijau malachite (taman, Andalusia) | `#3E6B4E` |
| Malam (adegan malam/titik balik) | `#141A2B` |

Satu episode boleh condong ke satu aksen sesuai latarnya (mis. Andalusia → malachite, Baghdad → lapis lazuli), tapi perkamen + tinta + emas selalu ada.

## Huruf

- **Judul & kartu bab:** Cormorant Garamond 600/700 (OFL)
- **Teks layar & label:** Lora 400/600 (OFL)
- **Aksen Arab** (nama kota, istilah, kaligrafi dekoratif): Amiri (OFL)
- File di `assets/fonts/` (belum diunduh; ambil dari Google Fonts, catat di `library/SUMBER.md`).

## Visual

- **Halaman sebagai panggung.** Layar = satu halaman manuskrip: tekstur perkamen, vignette pinggir lebih tua, bingkai ornamen tipis emas. Isi adegan berada di "jendela" ilustrasi di dalam bingkai.
- **Ilustrasi bergaya miniatur:** perspektif datar, warna mineral (lapis, cinnabar, malachite, emas), garis tinta halus (1,5–3 px, bukan tebal), arsitektur berkubah, tenda, kafilah, kapal, kota bertembok.
- **Lapisan parallax 2.5D:** tiap adegan 3–6 lapis (langit, latar jauh, bangunan, figur, ornamen depan) yang bergeser pelan dengan kecepatan berbeda.
- **Peta manuskrip** untuk latar tempat dan rute: garis pantai tinta, kota sebagai titik emas, rute digambar sebagai garis tinta yang memanjang.
- **Teks layar sedikit dan pendek:** nama tokoh, tempat, tanggal (H/M), istilah. Diletakkan di pita/kartusy (cartouche) ornamen, bukan pill modern.
- **Margin aman 16:9:** semua teks penting di dalam 96 px dari tepi kiri/kanan dan 64 px atas/bawah.

### 🔴 Adab visual (wajib)

- **Nabi Muhammad ﷺ, para nabi, istri-istri Nabi, dan para sahabat tidak pernah digambarkan dalam bentuk figur, wajah, maupun siluet.** Kehadiran mereka ditampilkan lewat kaligrafi nama di medalion emas, cahaya, tempat (rumah, masjid, gua), atau benda (unta, pedang, surat), dari kejauhan.
- Tokoh lain (khalifah setelah masa sahabat, ilmuwan, panglima, rakyat) boleh berupa figur bergaya miniatur **tanpa detail wajah**.
- Ayat Al-Qur'an yang tampil di layar ditulis benar (teks Utsmani) dan dicek ulang; jangan dipotong oleh transisi.
- Tidak ada adegan kekerasan grafis: perang digambarkan lewat formasi pasukan, bendera, peta, debu.

## Gerak & transisi

- Tempo pelan dan tenang: kamera dolly/pan lambat di atas lapisan, tidak ada zoom cepat atau pop memantul.
- **Ornamen tergambar sendiri:** bingkai, bintang-8, dan garis peta muncul lewat animasi stroke (seperti ditarik pena).
- **Transisi utama:** tinta menyebar menutup layar lalu surut, atau halaman dibalik (kartu bab).
- **Kilau emas:** sapuan cahaya lewat di ornamen/judul saat muncul.
- Kartu bab: "Bab I", "Bab II", ... + judul bab + ornamen; tahan ±2,5 dtk.

## Musik & SFX

- **Musik latar:** default sementara **tanpa musik instrumen** (belum diputuskan, lihat PROJECT.md). Isi suasana dengan ambience: angin gurun, pasar, ombak, derap kuda jauh, suara malam.
- **SFX andalan:** balik halaman (kartu bab, pembuka), goresan pena bulu (ornamen/peta tergambar), tetes/sebaran tinta (transisi), kilau lembut (emas), gemuruh rendah halus (titik balik).
- File di `assets/sfx/` (belum ada). SFX baru dicatat sumber dan lisensinya di `library/SUMBER.md`.

## Voiceover & tempo

- **Suara:** ElevenLabs, voice clone "Ibrahim Vatih" (id `FtKpdaL6roCVsnVEJ0SZ`), speed 1.0. Pipeline sama dengan seri Vatih (lihat `projects/ibrahim-vatih/GAYA.md` → Voiceover & tempo): per paragraf, `previous_text`/`next_text`, cek dengan `transcribe.py`.
- **Tempo:** untuk cerita panjang mulai dari **1,0–1,1x** (bukan 1,2x seperti Reels), diatur dengan ffmpeg `atempo`. Putuskan setelah episode 01 didengar.
- Jeda hening sesaat sebelum titik balik dan setelah kalimat ibrah.
- Kata yang rawan salah ucap (nama Arab: Khalid bin Walid, Hudaibiyah, Qadisiyah, dst.) ditulis secara fonetis di naskah VO bila perlu, dan dicek transkripnya.

## Caption

Subtitle tidak dibakar ke video; unggah file `.srt` ke YouTube (dari transkrip). Teks layar hanya untuk nama, tempat, tanggal, istilah.

## Thumbnail (wajib di setiap episode)

- `thumbnail.png` 1280×720 di root folder episode.
- Isi: satu ilustrasi kuat dari episode (kota, kapal, benteng, peta), judul 2–4 kata Cormorant Garamond 700 besar dengan satu kata emas, bingkai ornamen tipis, latar perkamen atau malam.
- Kontras tinggi: teks wajib terbaca di ukuran kecil (uji di lebar 320 px).
- Aturan adab visual di atas juga berlaku di thumbnail.

## Pembuka & penutup tetap

- **Pembuka:** halaman manuskrip terbuka, bintang-8 emas tergambar, logo/teks "Riva Sakina" (±5 dtk), SFX balik halaman.
- **Penutup:** halaman menutup perlahan, rangkuman satu kalimat, ajakan subscribe, "Wallahu a'lam."
