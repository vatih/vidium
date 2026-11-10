# Vidium

Dapur video Reels @vatih dan YouTube Riva Sakina: HyperFrames untuk visual, VoiceStudio untuk voiceover suara saya.

## Isi folder

| Folder | Isinya |
|---|---|
| `projects/` | Satu folder per **seri video** dengan karakter dan gaya yang sama. Di dalamnya ada episode-episode. |
| `templates/` | Cetakan project dan episode. Jangan diisi langsung. |
| `library/` | Aset umum yang bisa dipakai lintas seri: SFX, musik, gambar, font, model 3D, referensi suara. |
| `projects/ibrahim-vatih/` | Seri @vatih. Episode 01 = distribusi-mendekat. |
| `projects/lady-gambit/` | Seri Lady Gambit (ulasan catur, Reels, bahasa Inggris). |
| `projects/riva-sakina/` | Seri Riva Sakina (sejarah Islam, YouTube 16:9, gaya iluminasi manuskrip). |
| `hyperframes/`, `voicestudio/` | Mesin. Tidak perlu disentuh. |

## Susunan satu project

```
projects/nama-seri/
├─ PROJECT.md      konsep seri, penonton, pola episode, daftar episode
├─ KARAKTER.md     acuan karakter: tampilan, kepribadian, pose, suara
├─ GAYA.md         warna, huruf, gerak, musik, caption, intro/outro
├─ referensi/      contoh visual, moodboard
├─ assets/         aset tetap milik seri ini
│  ├─ karakter/    gambar / model 3D karakter, tiap pose & ekspresi
│  ├─ sfx/  music/  images/  fonts/  voice/
└─ episodes/
   ├─ 01-judul-episode/
   │  ├─ NASKAH.md
   │  ├─ referensi/
   │  └─ assets/   aset yang hanya dipakai episode ini
   └─ 02-.../
```

## Perintah

```powershell
.\new-project.ps1 "Nama Seri"
.\new-episode.ps1 nama-seri "Judul Episode"
```

Episode diberi nomor otomatis (01, 02, ...).

## Aturan aset

- **Karakter, musik tema, SFX andalan, logo seri** → `projects/<seri>/assets/`.
- **Aset khusus satu episode** → `episodes/<nn-judul>/assets/`.
- **Aset umum lintas seri** → `library/`.
- Saat render, HyperFrames hanya bisa membaca file di dalam folder episode, jadi aset seri/library disalin ke `assets/` episode ketika dipakai.
- Catat sumber dan lisensi aset baru di `library/SUMBER.md` (akun dipakai untuk bisnis).
