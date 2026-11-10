# Riva Sakina

- **Dibuat:** 2026-11-10
- **Platform:** YouTube (channel Riva Sakina)
- **Bahasa:** Indonesia (istilah Arab ditulis transliterasi, lihat KARAKTER.md → Penulisan)
- **Format:** video panjang 16:9 (1920×1080, 30 fps), ±8–15 menit per episode
- **Thumbnail:** wajib di setiap episode (`thumbnail.png` 1280×720, lihat GAYA.md → Thumbnail)

## Konsep seri

Kisah-kisah sejarah Islam diceritakan seperti membuka manuskrip tua: halaman perkamen, tinta, emas, dan ornamen geometri yang "tergambar" mengikuti cerita. Fokusnya peristiwa, tokoh, kota, dan peradaban: dari masa Nabi ﷺ, Khulafaur Rasyidin, Umayyah, Abbasiyah, Andalusia, Utsmani, sampai masuknya Islam ke Nusantara. Penonton datang untuk ceritanya, dan bertahan karena setiap episode menjawab "kenapa peristiwa ini penting sampai hari ini".

## Penonton

Muslim Indonesia usia 18–40 yang suka sejarah tapi tidak sempat membaca kitab tarikh tebal; orang tua yang mencari tontonan bermanfaat untuk keluarga.

## Pola episode

1. **Cold open** (±30–45 dtk): satu adegan paling dramatis dari kisahnya, lalu pertanyaan yang membuat penonton bertahan.
2. **Pembuka tetap**: halaman manuskrip terbuka + logo Riva Sakina (±5 dtk).
3. **Latar**: tahun (Hijriah & Masehi), tempat di peta manuskrip, keadaan dunia saat itu.
4. **Babak-babak cerita** (3–5 bab), masing-masing dibuka kartu bab bergaya iluminasi. Bab ini juga jadi **chapters** di deskripsi YouTube.
5. **Titik balik**: momen kunci, tempo melambat.
6. **Ibrah**: pelajaran yang relevan untuk hari ini, singkat dan tidak menggurui.
7. **Penutup tetap**: rangkuman satu kalimat, ajakan subscribe, "Wallahu a'lam."

## Akurasi sejarah (wajib)

- Setiap naskah punya bagian **Sumber** di `NASKAH.md`: kitab/buku rujukan (mis. Sirah Ibnu Hisyam, Tarikh ath-Thabari, Al-Bidayah wan Nihayah, ar-Rahiq al-Makhtum) dan bab/halaman bila ada. Sumber dicantumkan juga di deskripsi YouTube.
- Bila riwayat berbeda-beda (angka pasukan, tanggal, versi kejadian), narasi menyebut bahwa riwayatnya berbeda, bukan memilih satu diam-diam.
- Riwayat lemah/israiliyat tidak disampaikan sebagai fakta.
- Tanggal ditulis dua sistem: "13 H / 634 M".

## Alur produksi episode

Langkah bertanda **ACC** harus disetujui pengguna sebelum lanjut (sama seperti seri Vatih).

1. **Riset + kerangka bab → ACC.** Garis besar cerita, bab, dan daftar sumber.
2. **Naskah voiceover → ACC.** Satu blok = satu paragraf/scene, lengkap dengan ide visual.
3. **Voiceover.** ElevenLabs (voice clone Vatih) per paragraf, cek transkrip, gabung dengan ffmpeg. Kirim `vo-preview.mp3`.
4. **Animasi → ACC.** Bangun scene, check + snapshot, buka preview Studio HyperFrames.
5. **Thumbnail → ACC.**
6. **Render MP4** setelah animasi di-ACC. Perbarui tabel episode dan `NASKAH.md`.

## Daftar episode

| No | Judul | Status | Thumbnail |
|---|---|---|---|
| 00 | Uji gaya (pembuka + adegan Baghdad, 15 dtk, tanpa VO) | preview, menunggu ACC gaya | — |

## Hal yang belum diputuskan

- **Musik:** tanpa musik instrumen (hanya ambience + SFX) atau dengan musik latar. Default sementara: tanpa musik instrumen, lihat GAYA.md.
- **Gaya bahasa narasi:** default sementara bertutur santai-sopan (lihat KARAKTER.md), bukan slang penuh gaya Reels @vatih.
- **Ilustrasi:** dibuat dengan kode (SVG/HTML) di HyperFrames, atau gambar AI bergaya miniatur yang dianimasikan berlapis.
- **Shorts:** potongan 9:16 dari episode panjang, nanti.
