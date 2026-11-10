# Bisnis Ngga Harus Besar

Seri: Ibrahim Vatih · gaya 2D flat (dipilih 2026-11-09) · VO: ElevenLabs, voice clone "Ibrahim Vatih" · 79,8 s (VO 1,2x), 1080x1920, tanpa subtitle

Naskah per baris ada di `tools/lines.json`; audio per baris di `assets/voice/lines/`.

Alur kerja:
1. Ubah/buat ulang baris: `ELEVEN_VOICE_ID=FtKpdaL6roCVsnVEJ0SZ python ../../../lady-gambit/tools/elevenlabs_vo.py tools/lines.json assets/voice/lines <nomor>`
2. `python tools/assemble.py` → `assets/voice/vo.wav` + `tools/timing.json`
3. `python tools/build.py` → index.html, compositions/s1..s5 + captions (shot menempel di kata yang diucapkan)

Scene: S1 hook A/B + "berhasil = besar?" · S2 padahal / dua jalan / dua-duanya berhasil · S3 visi & skala · S4 penggaris orang lain, ikut-ikutan, capek · S5 pertanyaan balik, kartu screenshot, "besar itu pilihan", versimu, penutup + CTA komentar.

## Cover

![cover](cover.png)

`cover.png` (1080×1920) dibuat dengan `python tools/cover.py`. Kicker "KAMU TIM MANA?", judul "Bisnis ngga harus BESAR.", ilustrasi gedung (A) vs warung (B), dan pill "A atau B?". Tanpa foto dan identitas. Sudah dicek di crop grid 1080×1350.

- [x] cover.png sudah dibuat dan dicek di crop grid
