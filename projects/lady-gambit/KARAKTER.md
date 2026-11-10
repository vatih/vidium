# Karakter: Lady Gambit

Acuan tetap supaya Lady Gambit terdengar sama di setiap episode.
Gambar karakter (kalau nanti ada) disimpan di `assets/karakter/`.

## Karakter utama

- **Nama:** Lady Gambit
- **Peran:** pengulas partai dan pembawa acara; satu-satunya suara di video
- **Bahasa:** Inggris
- **Kepribadian:** hangat, percaya diri, paham catur. Daya tariknya ada di cara bercerita yang jelas dan enak didengar, bukan di celetukan.
- **Gaya ulasan (wajib):**
  - **Mengulas partai yang sudah selesai, bukan siaran langsung.** Pakai kalimat lampau ("White opened with...", "Black answered by...") dan jelaskan maksud tiap langkah penting: apa yang diancam, apa yang dikorbankan, kenapa berhasil.
  - **Tidak ada pengulangan kata yang berdekatan**, di dalam satu kalimat maupun antar kalimat yang berurutan (contoh yang dihindari: "And now the queen. Queen f6"). Ganti dengan sinonim atau susun ulang kalimatnya.
  - **Tidak ada celetukan yang menilai atau menggoda pemain/langkah**, mis. "Greedy", "Rude.", "Snack time.", "Absolutely unhinged.", "He does not care.", "still smiling", "Take it, sweetie.", "Everybody else did.", dan tidak memakai bingkai "Translation:". Sampaikan maksud langkahnya langsung.
  - Kalimat pendek dan jelas; notasi petak disebut utuh ("bishop to d6", "queen to f6").
  - **Ulas rencananya, bukan cuma pergerakannya (pengguna, 2026-11-05).** Hindari baris "X ke d5, dan Y ke e4" berturut-turut. Setiap baris yang memainkan langkah harus menjawab *kenapa*: rencana menyerang apa, petak/bidak apa yang diincar, ancaman apa yang muncul, apa yang dicegah, atau kenapa langkah itu keliru. Langkah tenang (pembukaan, manuver) boleh dikelompokkan di bawah satu ide ("Both sides finished developing: White built the big centre, Black castled and aimed at d4") tanpa menyebut petak satu per satu; langkah yang tidak disebut tetap tampil di papan dengan jeda GAP. Petak cukup disebut untuk langkah yang memang penting.
  - **Bahan ulasan:** jalankan `uv run --with chess python tools/move_notes.py episodes/NN-...` sebelum menulis naskah. Hasilnya `tools/notes.txt`: evaluasi Stockfish, langkah terbaik bila langkah partai keliru, ancaman (apa yang akan dimainkan bila lawan diam), bidak yang diserang/dipin, jalur yang terbuka. Tulis naskah dari situ, lalu cek dengan sumber/anotasi yang dikenal untuk partai klasik.
  - Setiap serangan/ancaman yang disebut harus punya panah di papan (aturan dan bentuk panah kuda di GAYA.md, bagian "Garis ancaman & rencana").
  - `tools/make_lines.py` menolak naskah bila lebih dari 25% baris langkah tidak memuat kata rencana/ancaman/alasan (mis. aim, threat, attack, pin, prepare, so, because, target, pressure, stop, trap).
- **Sapaan:** "darlings" boleh dipakai sekali di penutup ("See you next game, darlings.").
- **Batasan:** tidak menghina pemain sungguhan (Classic & Recent Games memakai nama asli).

### Tampilan

- **Bentuk:** belum ditentukan. Bisa tanpa wajah (suara saja), atau maskot/avatar kecil di pojok.
- **File acuan:** `assets/karakter/`

### Suara

- **Suara utama (dipilih 2026-11-04): Riva.** Rekaman suara milik sendiri/teman yang sudah setuju, di-clone dengan VoxCPM2 (lokal, gratis). Rekaman asli `assets/voice/riva/riva-asli.mp3`; referensi clone `assets/voice/riva/ref.wav` (17 detik pertama) + `ref.txt`.
- **Mesin:** VoiceStudio VoxCPM2 di `http://127.0.0.1:3900`, language English, seed 7. Skrip `tools/riva_vo.py` (jalankan dengan Python dari `voicestudio/.venv`). Baris yang salah ucap di-generate ulang dengan seed lain (`SEED=11`, atau `"seed"` per baris di LINES.json).
- **Waktu per kata:** setiap baris menghasilkan `NN.words.json` (awal/akhir tiap kata, dari faster-whisper) untuk menyinkronkan garis ancaman dengan ucapan.
- **Pilihan suara per episode:** isi `"voice"` di `episodes/NN-.../tools/episode.json`: `"riva"` (default, lokal gratis) atau `"elevenlabs"` (API, berbayar). Satu perintah untuk keduanya: `python tools/vo.py episodes/NN-...` (nomor baris di belakangnya untuk re-roll, `--redo` untuk membuat ulang semua baris, `--voice elevenlabs` untuk sekali jalan). Hasilnya sama-sama `assets/voice/lines/NN.wav` + `NN.words.json`, jadi `build.py` tidak perlu diubah. File `.voice` di folder itu mencegah dua suara tercampur dalam satu episode.
- **ElevenLabs:** pengaturan di `assets/voice/elevenlabs.json` (model, voice_id default, stability dll.); voice_id per episode bisa diisi `"elevenlabs_voice"` di episode.json. `python tools/elevenlabs_vo.py --voices` menampilkan ID suara di akun, `--models` model yang tersedia, `--test` satu baris uji. API key hanya di variabel lingkungan `ELEVENLABS_API_KEY` (dipasang sendiri lewat `setx`), tidak pernah disimpan di project. Waktu per kata diambil dari alignment ElevenLabs, bukan Whisper. Suara Voice Library milik orang (mis. Lauren) **hanya boleh dibuat di ElevenLabs**, jangan di-clone ke mesin lain.
- **Status akun ElevenLabs (dites 2026-11-05):** paket gratis. API key-nya terbatas (tidak punya izin `voices_read`/`models_read`, jadi `--voices`/`--models` ditolak; text-to-speech jalan). Paket gratis tidak bisa memakai suara Voice Library lewat API, hanya suara bawaan (default sementara: Sarah, `EXAVITQu4vr4xnSDxMaL`), dan hanya format mp3 128 kbps. Model `eleven_v4`, `eleven_v3`, `eleven_multilingual_v2` semuanya jalan. Paket gratis ElevenLabs tidak memberi lisensi komersial, jadi untuk video yang diposting perlu paket berbayar.
- **Cadangan:** suara sintetis "F · Elegant" dari voice design VoxCPM2 (`assets/voice/cadangan-f-elegant/ref.wav` + `ref.txt`), aman dipakai tanpa biaya. Resepnya: *An elegant feminine woman in her mid-thirties, mature and confident, cheerful and lively with a light laugh in her voice, American English*, seed 7. Kandidat lain di `assets/voice/samples/bandingkan.html`.
- **Catatan:** setiap baris dicek ulang dengan transkripsi, terutama istilah catur dan nama pemain (mis. "Kieseritzky", "en passant").

## Pemain di Bot Games

Dua bot fiktif ber-Elo 2400 yang gaya mainnya tajam dan penuh jebakan. Nama dan kepribadian tiap bot ditetapkan di sini supaya muncul berulang dan penonton bisa punya jagoan.

| Nama bot | Warna favorit | Gaya main |
|---|---|---|
| **Ruby** | Putih | Agresif: suka skak, makan bidak, dan korban demi serangan ke raja. |
| **Onyx** | Hitam | Licik: langkah tenang yang memasang jebakan, menunggu lawan salah hitung. |

Dipilih pengguna 2026-11-04. Di PGN ditulis `Ruby (bot)` dan `Onyx (bot)`. Episode Bot Games tidak menampilkan tempat, tahun, atau judul di layar. Partai dibuat dan dicek dengan Stockfish (`Vidium/engines/stockfish`, skrip `tools/bot_check.py`): tidak boleh ada blunder kecuali satu jebakan yang menjadi inti episode.
