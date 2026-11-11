# Utang Rp40 Triliun Dijamin Saham, Emang Boleh?

- **Seri:** Ibrahim Vatih
- **Rubrik:** Selancar
- **Format:** YouTube 16:9 (1920x1080); cover `cover.png` 1080x1920, thumbnail YouTube `thumbnail-youtube.png` 1280x720
- **Dibuat:** 2026-11-11
- **Status:** v1 (16:9 YouTube, 1920x1080, 4:52) sudah dirender, `renders/08-utang-40-triliun-dijamin-saham.mp4`
- **Durasi:** bebas (aturan Selancar), yang penting semua informasi termuat dan tetap enak ditonton

## Alur (centang tiap langkah)

- [x] 1. Naskah voiceover di-ACC pengguna
- [x] 2. Voiceover dibuat dan dicek (`vo-preview.mp3`)
- [x] 3. Animasi + cover di-ACC pengguna di preview Studio
- [x] 4. Render MP4 (`renders/08-utang-40-triliun-dijamin-saham.mp4`)

## Tujuan episode

Mengajak penonton berpikir kritis soal kredit Rp40 T dari Bank Mandiri (bank BUMN) ke PT Jhonlin Baratama milik Haji Isam, pengusaha yang dikenal dekat dengan lingkar kekuasaan. Fokusnya: kenapa agunan saham sebesar ini berisiko, kalau macet siapa yang sebenarnya menanggung, dan pertanyaan yang belum dijawab. Tanpa segmen "pelajaran yang bisa diambil".

## Catatan fakta

Sumber lengkap di `sumber/riset.md`.

- Peminjam adalah **PT Jhonlin Baratama** (Grup Jhonlin, milik Andi Syamsuddin Arsyad alias Haji Isam). Plafon Rp40 T, terpakai Rp17 T. Gadai saham diikat 30 Sep 2026, diungkap Bank Mandiri ke BEI 26 Okt 2026.
- Agunan: saham JARR dan PGUN, aset lain, rekening perusahaan. Cakupan 150% (klaim bank). Bank menyebut saham sebagai "second way out".
- POJK 40/2017: agunan saham boleh sebagai agunan tambahan, dihitung paling tinggi 50% harga pasar, tidak untuk jual beli saham. OJK: boleh untuk aksi korporasi.
- Risiko: analis menyorot harga JARR/PGUN sedang tidak bagus dan sahamnya kurang likuid (Kontan); analis mengingatkan kisah krisis 2008 (IDX Channel). Ekonom CORE: kredit sebesar ini biasanya lewat sindikasi.
- **Soal "langka":** gadai saham sendiri cukup umum di kalangan konglomerat. Yang tidak biasa adalah ukurannya (Rp40 T), dari satu bank BUMN, tanpa sindikasi. Eksekusinya yang langka (Hukumonline). Naskah memakai framing ini supaya akurat.
- BMPK 25% modal inti. Modal inti Mandiri ±Rp290 T (Pengungkapan Permodalan Q3 2025), ditambah AT1 perpetual bond Rp13,17 T per Sep 2026. Rp40 T ≈ 13–14% modal inti, jadi "belasan persen" di blok 07 benar. Angka Q3 2026 bank only belum terbaca langsung.
- Pasal 303 UU 37/2004 terverifikasi (Hukumonline): pengadilan tetap berwenang atas permohonan pailit walau ada klausul arbitrase, sepanjang utang memenuhi Pasal 2 ayat (1).
- Penggunaan dana: resmi capex tambang batu bara dan penunjang. Keterkaitan dengan akuisisi 30% BYAN (±Rp26,1 T, CSPA 16 Sep 2026) dikaitkan analis/Katadata, tidak dikonfirmasi bank. Perwakilan Haji Isam tidak menerangkan tujuan kredit (Bloomberg Technoz). Izin ESDM untuk akuisisi belum keluar.
- Kedekatan dengan kekuasaan: Haji Isam sepupu Menteri Pertanian Andi Amran Sulaiman (Mongabay, Jakarta Post). Jhonlin terlibat sejak awal di food estate Merauke, mendatangkan ±2.000 ekskavator (Tempo). Tempo menilai kriteria pemilihan mitra tidak jelas. Jakarta Post menyebut pengaruh Haji Isam menguat di pemerintahan Prabowo.
- Kasus suap pajak: Angin Prayitno (eks pejabat DJP) divonis 9 tahun (Feb 2022). KPK menyebut terbukti ada suap oleh Jhonlin lewat konsultan pajaknya; konsultan Agus Susetyo divonis 3 tahun. Hakim menilai suap itu inisiatif konsultan. **Haji Isam tidak pernah didakwa.** Wajib disebut di VO supaya adil.
- Kepemilikan negara di Mandiri ±52% (lewat Danantara). Dividen tahun buku 2024 Rp43,51 T, ±Rp22,6 T ke Danantara.
- UU BUMN 2025: kerugian BUMN bukan kerugian negara, direksi dilindungi business judgment rule, korupsi tetap bisa dijerat. Nomor UU tidak disebut di VO.
- Framing: kritis dan menggugat, tapi setiap klaim diatribusikan ke sumber. Tidak menuduh tindak pidana. Klarifikasi Mandiri dan OJK tetap ditampilkan.
- Nama emiten dibaca lengkap di VO, kode saham di layar. Angka ditulis dengan huruf. Label di layar tanpa titik dua.

## Gaya visual

Infinite canvas, satu gerakan kamera tanpa potongan, dikombinasi zoom-through. Kanvas seperti papan investigasi: kartu berita, pasal, angka, foto generik (tanpa wajah asli), dihubungkan benang/panah. Di blok 10 kamera mundur dan seluruh papan terlihat, dengan tanda tanya merah di titik-titik yang belum terjawab.

## Naskah

Satu blok = satu potong VO (`tools/lines.json`).

### 01 · Hook

> Empat puluh triliun rupiah. Dari bank milik negara. Ke perusahaan satu pengusaha yang dikenal dekat dengan lingkar kekuasaan. Jaminannya, saham. Kalo nanti macet, siapa yang nanggung? Yuk, kita selancar.

Visual: label SELANCAR 1–2 detik. Kolom pencarian diketik "kredit 40 triliun haji isam" (suara ketikan). Enter, kartu-kartu berita berjatuhan ke papan.

### 02 · Siapa Haji Isam?

> Kita kenalan dulu. Haji Isam, nama aslinya Andi Syamsuddin Arsyad. Kerajaan bisnisnya, Jhonlin Group, dari batu bara, sawit, sampai kapal. Dia sepupu Menteri Pertanian, Andi Amran Sulaiman. Perusahaannya ikut garap proyek food estate di Merauke, sampai datangin ribuan ekskavator. Tempo menulis, kriteria pemilihan mitranya ngga jelas.

Visual: zoom-through ke kartu profil (siluet, bukan foto). Benang merah ke tiga kartu.. Jhonlin Group / sepupu Mentan / food estate Merauke. Sumber Mongabay, Jakarta Post, Tempo.

### 03 · Catatan lama

> Nama perusahaannya juga pernah muncul di kasus suap pejabat pajak. Tahun dua ribu dua puluh dua, KPK bilang terbukti ada suap lewat konsultan pajak Jhonlin Baratama. Konsultannya divonis. Haji Isam sendiri ngga pernah didakwa. Dan perusahaan yang sama, sekarang dapet kredit empat puluh triliun.

Visual: kamera geser ke kartu arsip berita 2022, distempel tanggal. Label vertikal.. Suap pajak 2022 / Konsultan divonis / Haji Isam tidak didakwa. Panah dari kartu ini ke kartu "Rp40 T". Sumber Bisnis, Detik.

### 04 · Beritanya

> Sekarang beritanya. Bank Mandiri kasih plafon empat puluh triliun ke PT Jhonlin Baratama. Yang udah cair, tujuh belas triliun. Jaminannya saham dua perusahaan Haji Isam di bursa, Jhonlin Agro Raya dan Pradiksi Gunatama, ditambah aset lain dan rekening. Kata Mandiri, nilai jaminannya seratus lima puluh persen dari utang.

Visual: zoom-through ke kartu berita utama. Kartu fakta vertikal.. Plafon Rp40 T / Cair Rp17 T / Agunan JARR, PGUN, aset, rekening. Sumber Kompas, Bisnis.

### 05 · Boleh, tapi...

> Boleh ngga, saham jadi jaminan? Secara aturan, boleh. Ada Peraturan OJK nomor empat puluh tahun dua ribu tujuh belas. Syaratnya, saham cuma jaminan tambahan, nilainya cuma dihitung paling tinggi setengah harga pasar, dan duitnya ngga boleh buat jual beli saham. OJK bilang, ini masih sesuai aturan. Tapi boleh, belum tentu aman.

Visual: kartu pasal POJK 40/2017 dengan tiga syarat dicentang. Lalu stempel besar "BOLEH" retak jadi "BELUM TENTU AMAN".

### 06 · Kenapa berisiko

> Masalah pertama, harga saham itu naik turun. Analis bilang, harga dua saham ini lagi ngga bagus, dan sahamnya kurang likuid, alias susah dijual dalam jumlah besar. Ada analis yang sampai ngingetin krisis dua ribu delapan, waktu saham-saham yang digadaikan konglomerat anjlok barengan. Gadai saham itu sebenernya biasa. Yang ngga biasa, ukurannya. Empat puluh triliun, dari satu bank BUMN, tanpa dibagi ke bank lain lewat sindikasi.

Visual: grafik harga JARR dan PGUN bergoyang. Kartu "2008" dengan grafik jatuh. Lalu satu bank sendirian memikul karung Rp40 T, di sebelahnya bayangan beberapa bank yang biasanya berbagi beban.

### 07 · Seberapa besar buat Mandiri?

> Seberapa besar sih buat Mandiri? Dibanding total kredit Mandiri yang seribu enam ratus triliun, cuma dua setengah persen. Tapi dibanding modal intinya, kalo dihitung kasar, belasan persen. Aturannya, satu grup maksimal dua puluh lima persen. Jadi masih di bawah batas. Tapi ini satu grup, dengan satu jenis bisnis, batu bara.

Visual: dua lingkaran pembanding.. "dibanding total kredit 2,5%" / "dibanding modal belasan persen". Bar batas 25% dengan label kecil "perkiraan".

### 08 · Buat apa duitnya?

> Duitnya buat apa? Resminya, kata Mandiri, buat belanja modal tambang batu bara. Tapi waktunya pas banget. Dua minggu sebelum sahamnya digadai, Jhonlin Baratama sepakat beli tiga puluh persen saham Bayan Resources, raksasa batu bara, sekitar dua puluh enam triliun. Banyak analis yang ngaitin dua kejadian ini. Mandiri ngga pernah bilang begitu, dan perwakilan Haji Isam ngga mau jelasin tujuan kreditnya.

Visual: garis waktu di papan.. 16 Sep sepakat beli BYAN / 30 Sep saham digadai / 26 Okt diumumkan. Benang putus-putus antara BYAN dan kredit dengan tanda tanya. Sumber Katadata, Bloomberg Technoz.

### 09 · Rantainya

> Kalo dugaan itu bener, rantainya begini. Saham satu perusahaan dijaminkan, buat dapet utang dari bank negara, buat beli saham perusahaan lain. Utangnya dibayar dari batu bara. Semua bergantung ke satu hal, harga batu bara. Dan akuisisinya pun belum dapet izin dari Kementerian ESDM.

Visual: rantai panah melingkar.. saham JARR/PGUN → utang Mandiri → saham BYAN → batu bara → cicilan. Kamera mengikuti rantai, berhenti di grafik harga batu bara. Stempel "belum berizin" di kartu BYAN.

### 10 · Kalo macet

> Terus, kalo macet? Urutannya, bank ngajak restrukturisasi dulu. Kalo tetep macet, saham jaminannya dijual. Tapi di sini jebakannya. Jual saham sebanyak itu, yang susah dijual, harganya pasti jatuh. Makin banyak dijual, makin murah, makin ngga nutup utangnya. Makanya, eksekusi gadai saham di Indonesia jarang banget kejadian. Yang ada, bank malah bisa nyangkut pegang saham yang ngga laku.

Visual: tangga.. Restrukturisasi / Jual jaminan / PKPU atau pailit. Di anak tangga kedua, zoom-through ke lingkaran setan.. jual → harga jatuh → nilai jaminan turun → harus jual lagi. Sumber Hukumonline, Kontan.

### 11 · Harta pribadinya?

> Harta pribadi Haji Isam ikut ditagih? Belum tentu. Yang minjem itu PT, dan PT punya tanggung jawab terbatas. Harta pribadi baru bisa dikejar kalo dia kasih jaminan pribadi. Ada atau ngga, publik ngga tahu. Isi perjanjiannya tertutup, termasuk sengketanya diselesaikan di mana. Yang pasti, kalo sampai pailit, perkaranya tetap bisa dibawa ke Pengadilan Niaga.

Visual: garis pemisah tebal antara "harta PT" dan "harta pribadi". Dokumen perjanjian bergembok dengan tanda tanya di atasnya.

### 12 · Ujungnya siapa yang nanggung?

> Nah, pertanyaan utamanya. Kalo macet, siapa yang nanggung? Undang-Undang BUMN yang baru bilang, kerugian BUMN bukan kerugian negara. Direksinya juga dilindungi, selama keputusannya dianggap beritikad baik. Tapi coba ikutin duitnya. Mandiri itu lebih dari separuhnya milik negara. Tahun lalu, dua puluhan triliun dividennya masuk ke Danantara. Kalo kredit jumbo macet, laba turun, setoran ke negara ikut turun. Dan yang dipinjemin itu duit nasabah. Di atas kertas, bukan kerugian negara. Di dunia nyata, yang kena tetep kita.

Visual: zoom-through ke kartu UU BUMN, perisai di depan kursi direksi. Lalu kamera mengikuti aliran koin.. kredit macet → laba Mandiri turun → dividen ke Danantara turun → kas negara. Kartu terakhir.. "duit nasabah". Sumber Hukumonline, Katadata.

### 13 · Yang belum kejawab

> Jadi, masih banyak yang belum kejawab. Kenapa satu bank negara nanggung sendirian, tanpa sindikasi? Duitnya beneran buat tambang, atau buat beli Bayan? Ada jaminan pribadi atau ngga? Dan kalo yang minjem bukan orang yang dekat dengan kekuasaan, apa prosesnya bakal semulus ini?

Visual: kamera mundur jauh, seluruh papan investigasi terlihat. Empat tanda tanya merah menyala satu per satu di titik-titik yang belum terjawab.

### 14 · Penutup

> Menurut saya, kredit sebesar ini dari bank milik negara harus dibuka seterang-terangnya. Bukan karena pasti ada yang salah, tapi karena kalo macet, yang nanggung ujung-ujungnya publik. Kamu punya pertanyaan lain? Tulis di komentar ya. Semoga bermanfaat.

Visual: kamera pelan kembali ke kolom pencarian di tengah papan, kursor berkedip.

## Cover

- [x] `cover.png` 1080×1920 (standar seri, isi penting di pita 1080×1350), tanpa nama/foto/identitas, kicker SELANCAR. Thumbnail YouTube terpisah di `thumbnail-youtube.png` (1280×720).
