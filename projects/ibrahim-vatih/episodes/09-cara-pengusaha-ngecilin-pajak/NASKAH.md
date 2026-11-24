# Cara Pengusaha Ngecilin Pajak

- **Seri:** Ibrahim Vatih
- **Rubrik:** Selancar
- **Format:** Reels 9:16 (1080×1920)
- **Dibuat:** 2026-11-11
- **Status:** animasi + cover jadi, menunggu ACC di preview Studio
- **Durasi:** bebas (aturan Selancar), perkiraan ±3,5 menit di 1,2x

## Alur (centang tiap langkah)

- [x] 1. Naskah voiceover di-ACC pengguna
- [x] 2. Voiceover dibuat dan dicek (`vo-preview.mp3`)
- [ ] 3. Animasi + cover di-ACC pengguna di preview Studio
- [ ] 4. Render MP4

## Tujuan episode

Penonton paham bahwa "ngecilin pajak" itu punya tiga wilayah: **terang** (pakai fasilitas dan biaya yang memang diizinkan), **abu-abu** (akal-akalan yang sah di atas kertas tapi sedang dikejar DJP), dan **gelap** (pidana). Pulangnya bawa satu ukuran sederhana: transaksinya nyata atau cuma di atas kertas. Ditambah langkah praktis buat pelaku usaha kecil.

## Catatan fakta

Sumber lengkap di `sumber/riset.md`.

- PPh final 0,5% (PP 20/2026, berlaku 22 Apr 2026): untuk orang pribadi, PT Perorangan, koperasi, omzet ≤ Rp4,8 M; OP dan PT Perorangan tanpa batas waktu. CV, firma, PT biasa tidak lagi (transisi sampai tahun pajak 2026, perlu dicek ke teks PP sebelum dipakai di layar).
- Omzet Rp500 juta pertama tidak kena pajak, hanya orang pribadi (UU HPP). Contoh: omzet Rp1 M → pajak Rp2,5 juta setahun.
- Pasal 31E: PT dengan omzet ≤ Rp50 M dapat diskon 50% tarif (22% → 11%) atas bagian laba dari omzet sampai Rp4,8 M, tanpa permohonan. Contoh: omzet Rp4 M, laba Rp400 jt → Rp88 jt jadi Rp44 jt.
- Biaya boleh dikurangkan kalo untuk mendapatkan, menagih, memelihara penghasilan. Pengeluaran pribadi pemilik tidak boleh. Entertainment wajib daftar nominatif. Rugi bisa dibawa 5 tahun. Zakat lewat BAZNAS/LAZ resmi mengurangi penghasilan. Riset sampai 300%, vokasi sampai 200%.
- Pecah usaha: temuan DJP, 14 wajib pajak memegang 51 UMKM, satu orang bisa punya 50 UMKM; omzet bisa digabung per pemilik manfaat.
- Transfer pricing: DJP menyebutnya penyebab utama potensi kehilangan PPh badan. Pajak minimum global 15% berlaku sejak 2025 untuk grup raksasa.
- Faktur fiktif: Jan 2026 DJP serahkan tersangka dengan kerugian ±Rp170 M. Angka tahun penjara tidak disebut karena sumber berbeda.
- Suap: Angin Prayitno, eks pejabat DJP, divonis 9 tahun (2022). Tidak menyebut nama perusahaan (sudah dibahas di ep 08).
- Tax ratio 2025 9,31% PDB.
- Framing: edukasi, bukan nasihat pajak. Tidak mengajari cara melanggar; wilayah abu-abu dan gelap disebut sebagai yang sedang dikejar/dipidana.

## Gaya visual

Infinite canvas, satu gerakan kamera tanpa potongan, zoom-through. Kanvasnya **satu peta jalan bercabang tiga** yang keluar dari kolom pencarian: jalur **terang** (hijau), **abu-abu**, dan **gelap** (merah tua). Kamera menyusuri jalur satu per satu; tiap fasilitas/modus jadi "rambu" di pinggir jalan. Di blok 12 kamera mundur dan seluruh peta terlihat, dengan garis tipis "nyata vs di atas kertas" memisahkan jalur terang dari dua jalur lainnya.

## Naskah

Satu blok = satu potong VO (`tools/lines.json`).

### 01 · Hook

> Ada pengusaha yang omzetnya miliaran, tapi pajaknya cuma jutaan setahun. Dan dia ngga ngelanggar aturan apa pun. Di sisi lain, ada juga pengusaha yang ngecilin pajaknya, terus berakhir di kejaksaan. Bedanya di mana? Yuk, kita selancar.

Visual: label SELANCAR 1–2 detik. Kolom pencarian diketik "cara pengusaha mengurangi pajak" (suara ketikan). Enter, jalan keluar dari kolom pencarian lalu bercabang tiga, belum diberi label.

### 02 · Tiga jalur

> Begitu digoogling, hasilnya campur aduk. Ada artikel resmi dari Ditjen Pajak, ada tips dari konsultan, ada juga berita orang yang ditangkep. Kalo dipetain, semua cara itu masuk ke tiga jalur. Jalur terang, yang emang dikasih negara. Jalur abu-abu, sah di atas kertas tapi lagi diincer. Dan jalur gelap, alias pidana.

Visual: kartu hasil pencarian berjatuhan (pajak.go.id, DDTC, berita kejaksaan), masing-masing tertarik ke salah satu cabang. Label cabang diketik satu per satu, ditumpuk vertikal.. Terang / Abu-abu / Gelap.

### 03 · Terang 1, pajak omzet setengah persen

> Kita mulai dari yang terang. Pertama, pajak UMKM. Kalo omzet setahun masih di bawah empat koma delapan miliar, pajaknya cuma setengah persen dari omzet. Dan khusus usaha perorangan, lima ratus juta pertamanya ngga kena pajak sama sekali. Jadi warung yang omzetnya satu miliar setahun, pajaknya cuma dua setengah juta. Aturan terbaru tahun ini, fasilitas ini berlaku tanpa batas waktu buat orang pribadi.

Visual: zoom-through ke rambu pertama. Hitungan dibangun baris demi baris.. Omzet Rp1 M / dikurangi Rp500 jt bebas / × 0,5% / = Rp2,5 jt. Stempel "PP 20/2026". Sumber DJP, DDTC.

### 04 · Terang 2, diskon tarif buat PT

> Kalo usahanya udah PT, tarif normalnya dua puluh dua persen dari laba. Tapi ada diskon setengahnya, namanya Pasal tiga satu E. Syaratnya, omzet di bawah lima puluh miliar. Misal omzetnya empat miliar, labanya empat ratus juta. Pajaknya yang harusnya delapan puluh delapan juta, jadi empat puluh empat juta. Dan ini ngga perlu ngajuin apa-apa, tinggal dipake waktu lapor SPT.

Visual: kamera geser ke rambu kedua. Dua batang dibandingkan.. Rp88 jt menyusut jadi Rp44 jt. Label kecil "tanpa permohonan". Sumber DDTC.

### 05 · Terang 3, biaya yang sah

> Ketiga, dan ini yang paling sering kelewat, biaya. Pajak PT dihitung dari laba, bukan omzet. Jadi semua biaya yang beneran buat nyari duit, boleh ngurangin laba. Gaji karyawan, sewa, iklan, makan siang tim. Jamu klien juga boleh, asal dicatat lengkap, siapa dan buat apa. Yang ngga boleh, biaya pribadi pemilik. Liburan keluarga yang dicatat jadi biaya kantor, itu bakal dicoret.

Visual: struk-struk berjatuhan ke dua keranjang.. "untuk usaha" diterima (centang hijau), "pribadi pemilik" ditolak (coretan merah di struk liburan). Kartu kecil "daftar nominatif" untuk struk jamuan klien.

### 06 · Terang 4, yang jarang dipake

> Masih ada lagi yang jarang dipake. Kalo tahun ini rugi, ruginya bisa dibawa buat ngurangin laba sampai lima tahun ke depan. Zakat yang dibayar lewat BAZNAS atau lembaga zakat resmi, bisa ngurangin penghasilan kena pajak. Dan kalo perusahaan bikin penelitian, biayanya bisa dihitung sampai tiga kali lipat. Semua ini legal, karena negara emang sengaja ngasih insentif.

Visual: tiga rambu kecil berjajar vertikal.. Rugi dibawa 5 tahun / Zakat lewat BAZNAS / Riset dihitung sampai 300%. Masing-masing dengan ikon doodle. Sumber DDTC, CNBC Indonesia.

### 07 · Abu-abu 1, pecah usaha

> Sekarang jalur abu-abu. Yang paling rame, pecah usaha. Omzetnya udah lewat empat koma delapan miliar, terus dipecah jadi beberapa badan usaha, atas nama istri, anak, atau saudara, biar masing-masing tetep kecil. Data Ditjen Pajak nunjukin, ada empat belas wajib pajak yang megang lima puluh satu UMKM. Bahkan ada satu orang yang punya lima puluh UMKM sekaligus.

Visual: kamera pindah ke cabang abu-abu. Satu toko besar terbelah jadi banyak toko kecil, tiap toko punya label omzet tepat di bawah garis Rp4,8 M. Angka "14 wajib pajak → 51 UMKM" dibangun. Sumber DDTC (data DJP).

### 08 · Abu-abu 2, kenapa ngga aman

> Kenapa abu-abu? Karena di atas kertas, tiap badan usaha itu sah. Tapi Ditjen Pajak sekarang bisa ngegabungin omzetnya, kalo ketahuan pemilik aslinya orang yang sama. Begitu digabung, lewat batas, fasilitasnya hilang, ditambah kekurangan pajak dan sanksinya. Yang tadinya hemat, malah jadi tagihan.

Visual: toko-toko kecil ditarik benang ke satu siluet "pemilik manfaat", lalu menyatu kembali jadi satu toko besar. Label omzet melonjak melewati garis Rp4,8 M, rambu "0,5%" tercabut, muncul kartu tagihan.

### 09 · Abu-abu 3, versi raksasa

> Di level perusahaan raksasa, ada versinya sendiri. Namanya transfer pricing. Grup perusahaan jual beli antar anak usahanya sendiri, dengan harga yang diatur, biar labanya numpuk di negara yang pajaknya rendah. Ditjen Pajak nyebut ini salah satu penyebab utama pajak perusahaan bocor. Makanya sejak tahun lalu, grup raksasa kena pajak minimum global, lima belas persen, di mana pun labanya diparkir.

Visual: peta mini dua negara, koin laba mengalir lewat panah putus-putus dari pabrik di Indonesia ke kotak di pulau kecil berlabel "pajak rendah". Lalu perisai "pajak minimum global 15%" menutup kotak itu. Sumber DDTC, PMK 136/2024.

### 10 · Gelap 1, faktur fiktif

> Terus jalur gelap. Yang paling sering ketangkep, faktur pajak fiktif. Pembeliannya ngga pernah ada, tapi fakturnya dibuat, biar pajak yang disetor kelihatan kecil. Awal tahun ini, Ditjen Pajak nyerahin tersangka kasus kayak gini ke kejaksaan, kerugian negaranya seratus tujuh puluh miliar. Ancamannya penjara, plus denda yang berlipat-lipat dari pajaknya.

Visual: kamera turun ke cabang gelap, warna meredup. Faktur dicetak, lalu disorot senter.. barang di gudangnya kosong. Stempel "FIKTIF". Kartu berita Jan 2026, Rp170 M. Sumber DJP, Tirto.

### 11 · Gelap 2, omzet disembunyiin dan suap

> Sisanya, cara-cara klasik. Omzet ngga dilaporin, transaksi dibikin tunai semua biar ngga kelacak. Atau yang paling parah, nyuap pemeriksanya. Inget kasus Angin Prayitno, eks pejabat pajak yang divonis sembilan tahun karena nerima suap. Yang ngasih suap pun ikut kena. Jalur ini murah di depan, tapi mahal banget di belakang.

Visual: tumpukan uang tunai, garis lacak putus. Lalu amplop berpindah tangan, ditangkap palu hakim. Kartu "Divonis 9 tahun, 2022". Sumber Katadata.

### 12 · Garis pemisahnya

> Jadi, garis pemisahnya di mana? Cukup satu pertanyaan. Transaksinya nyata, atau cuma di atas kertas? Jalur terang itu semuanya nyata. Biayanya beneran keluar, usahanya beneran kecil, zakatnya beneran dibayar. Jalur abu-abu dan gelap, isinya bikin sesuatu kelihatan beda dari aslinya. Dan itu yang dikejar.

Visual: kamera mundur jauh, seluruh peta tiga jalur terlihat. Garis tangan putus-putus tergambar di antara jalur terang dan dua jalur lain, dengan label diketik.. "nyata" / "di atas kertas".

### 13 · Buat pelaku usaha

> Buat yang usahanya masih kecil, tiga hal ini udah cukup buat mulai. Pisahin rekening usaha sama rekening pribadi. Simpen semua bukti biaya. Dan cek, fasilitas mana yang usahamu berhak pake. Kalo ragu, tanya konsultan pajak. Bayarannya biasanya lebih murah dari denda.

Visual: tiga kartu tugas ditumpuk vertikal, dicentang satu per satu.. Pisahkan rekening / Simpan bukti biaya / Cek fasilitas. Label kecil di bawah.. "ini bukan nasihat pajak".

### 14 · Penutup

> Tahun lalu, pajak yang masuk cuma sembilan koma tiga persen dari ekonomi kita. Turun dari tahun sebelumnya. Menurut saya, hemat pajak itu hak. Tapi ngakalin pajak, itu sama aja ngambil bagian orang lain. Kamu udah pake fasilitas yang mana? Tulis di komentar ya. Semoga bermanfaat.

Visual: angka "9,31%" diketik di atas peta. Kamera pelan kembali ke kolom pencarian di awal jalan, kursor berkedip. Sumber DDTC, Bisnis.

## Cover

- [x] `cover.png` 1080×1920 (standar seri, isi penting di pita 1080×1350), tanpa nama/foto/identitas, kicker SELANCAR, kata kunci besar "PAJAK".

## Catatan

Aset khusus episode ini ada di `assets/`. Aset seri ada di `../../assets/`.
