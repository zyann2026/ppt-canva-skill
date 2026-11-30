# Style Guide PPT Canva Universal

Dokumen ini adalah pasangan visual dari `tokens_and_gates.json`. File JSON mengatur logika keras, workflow, token, dan gate. Dokumen ini mengatur detail visual: tipografi, grid, komposisi komponen, warna, batas pop-up, tabel manual, dan checklist QA.

Bila ada konflik: `tokens_and_gates.json` menang untuk batas keras dan urutan kerja. Dokumen ini menang untuk detail visual yang tidak dijadikan batas keras di JSON.

## 1. Prinsip visual

Template adalah DNA visual sekaligus batas geometri. Pertahankan tumpukan background, panel, warna, font, ritme jarak, bingkai foto, kartu, dan dekorasi template. Layout baru hanya merakit ulang elemen yang sudah ada di template.

Jangan menyederhanakan background menjadi satu warna dominan bila template memakai tekstur, grid, gradasi, foto, atau panel berlapis. Render final wajib dibandingkan berdampingan dengan thumbnail template asli.

## 2. Alur interaksi satu putaran

Gate terkait: `single_turn_confirmation_gate`.

Bila pengguna hanya mengirim link Canva, agen bertanya satu kali di awal:

- topik PPT yang ingin dibuat;
- rekomendasi materi: pilihan topik beserta garis besar isi per bagian;
- rekomendasi mode elemen: template apa adanya, ganti elemen relevan, atau tanpa elemen spesifik.

Sesudah jawaban diterima, agen langsung masuk ke kunci token dan tes slide. Jangan memecah konfirmasi topik dan mode elemen menjadi dua putaran tanya-jawab, kecuali pengguna sudah memberi instruksi lengkap sejak awal.

## 3. Ekstraksi token dan fallback visual

Gate terkait: `token_gate`.

Urutan ekstraksi utama:

1. Baca desain Canva dan ekspor PPTX bila tersedia.
2. Ekstrak token dari XML: posisi `x, y`, ukuran `cx, cy`, z-order, `fontRef`, warna, media, dan relasi slide.
3. Ambil thumbnail halaman untuk verifikasi visual.

Fallback visual dipakai bila XML/API terbatas atau koordinat tidak terbaca sempurna:

1. Gunakan screenshot/thumbnail template sebagai acuan grid.
2. Tandai margin, panel, zona judul, kolom, garis pemisah, bingkai foto, kartu, dan dekorasi.
3. Ukur proporsi relatif terhadap lebar dan tinggi slide.
4. Catat token dengan tingkat keyakinan `medium` atau `low` untuk bagian yang tidak pasti.
5. Bandingkan render tes dengan thumbnail asli sebelum membangun deck penuh.

Fallback visual tidak boleh menjadi alasan mengganti font template dengan Arial, Calibri, atau font generik lain.

## 4. Grid dan geometri

Gate terkait: `layout_invention_gate`, `text_safe_zone_gate`.

- Kunci margin kiri, kanan, atas, dan bawah dari template.
- Kunci posisi dan ukuran panel utama, termasuk radius sudut dan bayangan bila ada.
- Kunci zona judul dan zona isi untuk setiap keluarga layout.
- Hitung batas kolom dari batang tepi, garis pemisah, panel, dan bingkai foto.
- Kotak teks judul dan isi harus berada di dalam zona aman kolomnya.
- Teks tidak boleh menyentuh batang tepi, garis pemisah, panel, foto, bingkai foto, ikon, atau dekorasi.
- Uji irisan wajib dihitung dari bounding box, bukan ditebak. Setiap kotak teks diuji terhadap setiap shape non-teks pada slide yang sama. Irisan lebih dari 0 dengan foto/panel/dekorasi/garis berarti gagal, kecuali teks berada di dalam kartu atau panel wadahnya sendiri.
- Teks tidak boleh berada di atas foto, di belakang foto, atau tertutup foto sebagian.
- Bila kotak teks bawaan template terlalu lebar dan menembus kolom sebelah, persempit kotak itu ke batas kolomnya.
- Judul yang membungkus dua baris harus diberi ruang vertikal cukup atau dipersingkat.

## 5. Rekomposisi layout wajib

Gate terkait: `content_layout_map`, `creativity_gate`, `layout_recomposition_gate`, `layout_variety_gate`, `qa_gate`.

Ekspresi desain berarti mengubah ritme visual antar-slide, bukan menyalin halaman template lalu mengganti teks. Kecuali Cover, setiap slide isi wajib direkomposisi dari komponen template: judul, kartu, bingkai foto, angka, panel, dan dekorasi dibongkar lalu dirakit menjadi grid baru sesuai alur cerita konten.

Cross-slide component mixing diizinkan dan didorong. Contoh: bingkai foto dari halaman 3 template dipadukan dengan gaya kartu dari halaman 7 template, selama warna, font, margin, radius sudut, dan ritme jarak tetap mengikuti token terkunci.

Pola remix yang diharapkan:

- Daftar poin vertikal template dapat diubah menjadi tata letak horizontal 3 kolom.
- Posisi foto bergantian kiri dan kanan antar-slide agar ritme tidak monoton.
- Kartu standar dapat menjadi layout perbandingan asimetris 7+5.
- Urutan atau langkah: nomor, timeline, atau alur bertahap.
- Perbandingan: tabel kecil atau dua kolom.
- Kategori: kartu sejajar.
- Data: tabel kecil atau grafik sederhana dari elemen template.
- Cerita atau contoh: foto besar dan teks pendek.
- Definisi: panel teks utama dengan satu elemen pendukung.

List angka hanya untuk urutan, peringkat, atau langkah. Satu keluarga layout maksimal 2 slide isi per deck dan tidak berurutan. Sebelum membangun, hitung rencana keluarga layout seluruh deck; QA gagal bila satu keluarga mendominasi.

Anti-Template-Clone: bila susunan koordinat elemen slide isi identik lebih dari 80% dengan halaman bawaan template asli, slide gagal QA karena terlalu kaku dan wajib direkomposisi ulang dengan cara yang tetap aman.

Batas keselamatan rekomposisi, mengalahkan anti-clone:

- Rekomposisi memindahkan grup komponen utuh, bukan kotak teks sendirian. Bingkai foto bergerak bersama fotonya; kartu bergerak bersama teks di dalamnya.
- Sebelum memindah, buat peta komponen: bounding box dan jenis tiap shape pada slide itu.
- Posisi baru hanya boleh menempati zona kosong yang lolos uji irisan dan zona aman yang dihitung ulang.
- Bila rekomposisi membuat teks menimpa foto atau tertutup foto, rekomposisi itu batal. Pilih susunan lain atau pertahankan zona aman asli.
- Tes slide paling berisiko wajib dirender dan diperiksa visual. Satu tabrakan saja berarti berhenti dan perbaiki sebelum deck penuh.

## 6. Tipografi, warna, dan komponen

Gate terkait: `token_gate`, `qa_gate`.

### Tipografi

- Pakai font judul dan font isi dari template, termasuk `fontRef` bila terbaca.
- Font asli wajib terpasang di mesin render sebelum PDF dibuat.
- Elemen berulang seperti angka 1, 2, 3 wajib memakai font, ukuran, dan ketebalan yang sama persis.
- Angka atau ikon di dalam lingkaran/kartu wajib terlihat simetris secara optik di tengah wadahnya, bukan hanya kotak teksnya sejajar.
- Bila metrik font membuat glyph terlihat naik atau turun, geser posisi teks sampai terlihat tengah pada render final.

### Warna

- Kunci warna background, panel, judul, isi, aksen, garis, dan teks redup dari template.
- Jangan menambah warna baru yang tidak punya padanan di template.
- Kontras teks terhadap panel harus tetap terbaca pada render PDF.

### Komponen

- Kartu, panel, bingkai foto, badge angka, dan dekorasi mengikuti bentuk template.
- Elemen spesifik yang tidak mendukung isi wajib diganti elemen se-gaya yang relevan atau dihapus.
- Relevansi topik lebih penting daripada mempertahankan elemen bawaan yang salah konteks.
- Foto wajib sesuai isi slide itu sendiri. Jangan memakai ulang foto slide lain untuk topik berbeda.
- Media background yang dipakai bersama banyak slide tidak boleh diganti foto konteks.

## 7. Elemen pop-up dan dekorasi

Gate terkait: `placement_collision_gate`, `photo_context_gate`.

Pop-up boleh menembus tepi panel bila gaya template memang begitu dan komposisi tetap seimbang. Pop-up tidak boleh menutup teks, angka, tabel, grafik, atau membuat area baca sulit dibaca.

Batas keras pop-up:

- Slide isi: maksimal 2 elemen pop-up besar.
- Cover atau penutup: maksimal 3 elemen pop-up besar.
- Lebar pop-up besar: maksimal 32% lebar slide, kecuali gambar utama.
- Tinggi pop-up besar: maksimal 45% tinggi slide, kecuali gambar utama.
- Ikon kecil: maksimal 12% lebar slide.
- Pop-up boleh menembus tepi panel maksimal 25% lebar elemen.
- Zona pop-up hanya tepi panel, sudut slide, atau ruang kosong tanpa teks/data.
- Kotak pop-up, ikon, dan dekorasi tidak boleh beririsan dengan kotak teks.
- Bila ragu relevan atau tidak, kecilkan atau hapus elemen. Jangan menambah elemen hanya untuk mengisi ruang kosong.

Urutan lapisan wajib dicek sesudah ekspor/impor PPTX. Elemen yang seharusnya di belakang kartu tidak boleh muncul di atas teks.

## 8. Tabel manual

Gate terkait: `table_gate`.

Tabel manual hanya dibuat dari panel/kartu template yang sudah ada, dengan posisi judul dan margin template.

Batas tabel manual:

- Maksimal 3-4 kolom.
- Maksimal 5 baris, termasuk baris header.
- Teks sel harus pendek dan tidak membungkus berlebihan.
- Panel tabel berada di bawah teks; garis berada di bawah teks; tidak ada shape yang menutup sel.

Jika data melebihi batas:

1. Pecah menjadi beberapa slide, atau
2. Ubah menjadi layout kartu/poin yang tetap memakai token template.

Jangan memaksakan tabel besar dari banyak shape kecil karena rawan merusak struktur XML dan membuat PDF bergeser.

## 9. Checklist QA final

Gate terkait: `qa_gate`, `test_slide_gate`, `text_box_overlap_gate`, `placement_collision_gate`, `text_safe_zone_gate`.

Sebelum menyatakan selesai, periksa setiap halaman PDF final satu per satu:

- Background sama kelasnya dengan template asli.
- Panel utama tetap ada dan tidak berubah bentuk.
- Font judul dan isi sesuai template dan terpasang saat render.
- Judul tidak tertutup elemen.
- Teks isi tidak terpotong, tidak tertutup garis, ikon, atau dekorasi.
- Kotak teks tidak menembus kolom sebelah.
- Angka berulang konsisten font, ukuran, ketebalan, dan simetri optiknya.
- Foto sesuai konteks slide.
- Elemen spesifik relevan dengan topik atau sudah dihapus.
- Pop-up memenuhi batas jumlah, ukuran, zona, dan jarak dari teks.
- Tabel manual tidak melebihi 4 kolom dan 5 baris.
- Jumlah slide sesuai outline konten, bukan kuota template.
- Tidak ada Lorem ipsum, teks contoh template, atau ruang kosong berlebihan.
- Urutan lapisan benar sesudah ekspor/impor.
- File akhir adalah PDF hasil render terverifikasi; PPTX/Canva hanya sumber edit.

Satu item gagal berarti perbaiki lalu render ulang. Jangan mengirim deck sebagai selesai bila masih ada cacat visual yang diketahui.

## 11. Protokol audit wajib sebelum kirim

Audit bukan sekadar melihat contact sheet. Jalankan empat audit ini sesudah render terakhir, dan ulangi sesudah setiap perbaikan:

1. **Audit peta shape.** Daftar semua shape teks template beserta ID, posisi, ukuran kotak, dan ukuran font. Setiap shape teks wajib punya keputusan tertulis: diganti teks topik, dihapus, atau dipertahankan karena memang bagian topik. Pemetaan berdasarkan urutan kemunculan saja dilarang; pemetaan wajib per peran shape (judul, label, isi, metrik, brand, kontak).
2. **Audit teks sisa.** Ekstrak seluruh teks PDF/PPTX final lalu cari teks bawaan template: Lorem ipsum, nama brand template, nama orang contoh, label generik (Service, Solution, Advantage, Problem), kontak contoh, dan judul agenda bawaan. Satu temuan saja = gagal. Audit ini wajib mekanis (pencarian teks), bukan hanya visual.
3. **Audit muat teks.** Untuk judul, metrik lingkaran, dan label besar, periksa kata per kata pada render ukuran penuh: tidak ada kata terbelah (mis. "Duni/a", "Terim/a"), tidak ada judul dua baris yang menimpa isi di bawahnya, dan caption tidak tertutup kata besar. Bila kata tidak muat, persingkat teks atau turunkan ukuran font shape itu; jangan biarkan wrap memecah kata.
4. **Audit visual per slide ukuran penuh.** Buka tiap slide sebagai gambar ukuran penuh satu per satu, bukan hanya contact sheet. Contact sheet hanya untuk melihat keragaman deck. Catat cacat per slide, perbaiki, render ulang, lalu audit ulang slide yang berubah dan slide tetangganya.

Deck hanya boleh dikirim bila keempat audit bersih pada render yang sama dengan file yang dikirim.

## 12. Solusi akhir anti-kelewat

MD pasif tidak cukup, karena agen bisa membaca sebagian lalu tetap membangun. Solusi akhirnya: aturan wajib diubah menjadi **manifest audit per deck** sebelum membangun.

1. Ekstrak semua gate relevan menjadi item manifest ber-ID: `RULE-COVERAGE`, `SHAPE-MAP`, `VISUAL-RELEVANCE`, `ELEMENT-COMPLETENESS`, `RESIDUAL-TEXT`, `TEXT-FIT`, `VISUAL-AUDIT`. `ELEMENT-COMPLETENESS` gagal bila ikon/dekorasi terpotong tepi slide atau tertutup sebagian panel/teks; auditnya wajib menghitung bounding box terhadap tepi slide dan irisan panel/teks, bukan hanya melihat sekilas.
2. Setiap item wajib punya bukti, bukan klaim: inventaris shape, inventaris elemen visual, hasil pencarian teks sisa, render PDF final, dan gambar tiap slide ukuran penuh.
3. Inventaris elemen visual wajib mencakup ikon, foto, chart, logo brand, dan dekorasi spesifik. Objek dekorasi pada overlay/latar (mis. dadu, ceri, tangan, jamur) tetap wajib inventaris; kelas gaya template tidak memberi pengecualian relevansi. Setiap elemen wajib diputuskan: relevan, diganti elemen se-gaya yang relevan, atau dihapus. Ikon bawaan yang salah konteks adalah gagal, walau teksnya sudah benar. Pengganti wajib se-tipe dengan elemen lama: template ilustratif memakai elemen ilustratif bertekstur, bukan shape native flat; relevansi tanpa kesetipean gaya adalah gagal.
4. Pengiriman terblokir bila satu item manifest belum PASS atau buktinya tidak ada. Agen dilarang menyatakan selesai dari ingatan bahwa aturan "sudah dibaca".
5. Sesudah perbaikan, audit diulang pada render baru. Bukti lama tidak berlaku untuk file baru.

## 13. Skala font dan kepadatan isi

Ukuran font isi tidak boleh diwarisi membabi buta dari template. Template sering memakai font kecil untuk teks contoh panjang; isi final yang pendek wajib diskalakan naik sampai terbaca nyaman di layar HP dan mengisi panel secara proporsional.

- Panel lebar dengan teks pendek: naikkan font isi, jangan biarkan teks kecil di ruang kosong besar.
- Teks panjang: persingkat dulu; turunkan font hanya sampai tetap terbaca.
- Audit `FONT-SCALE` gagal bila isi terlihat kecil di panel lebar, panel kosong berlebihan, atau pembaca harus memperbesar manual untuk membaca isi.

## 10. Katalog komponen dan loop refleksi visual

Pola adopsi terbaik: pisahkan token brand/style yang terkunci dari katalog komponen yang boleh dikombinasikan. Sebelum membangun deck, catat setiap komponen template sebagai blok bangunan: peran, halaman asal, bounding box, zona aman, gerakan yang diizinkan, dan tumpang tindih yang dilarang. Slide baru dirakit hanya dari katalog ini, termasuk campuran lintas halaman, selama token tetap sama dan uji irisan lolos.

Loop refleksi visual wajib berbasis render:

1. Render slide tes dan deck menjadi PDF/gambar.
2. Inspeksi setiap gambar slide satu per satu.
3. Catat cacat per slide: tabrakan teks-foto, teks terpotong, ruang kosong berlebih, elemen tidak relevan, font fallback.
4. Revisi terarah hanya pada cacat yang tercatat.
5. Render ulang dan inspeksi lagi sampai bersih.
6. Verifikasi file terkirim sama dengan versi yang direview.

Satu cacat tabrakan yang belum terperbaiki menghentikan pengiriman deck.


## Urutan kerja wajib

### 1. Analisis template dulu
Baca semua halaman PPT template. Catat warna, font, komponen, keluarga layout, dan pola penempatan tiap slide: posisi judul, foto, panel, dan ritme jaraknya.

### 2. Draf materi dan analisis isi konten
Bila topik sudah ada tetapi outline belum lengkap, tampilkan dulu draf materi ke pengguna: daftar slide/bagian beserta inti materi tiap slide dalam poin singkat. Minta persetujuan atau perubahan sebelum membangun, kecuali pengguna sudah memberi outline lengkap atau berkata eksplisit bangun/gas sekarang. Sesudah outline disetujui, pecah materi per slide dan tentukan jenis isi tiap slide: urutan, kategori, perbandingan, data, atau cerita.

### 3. Peta penempatan per slide
Cocokkan jenis isi dengan pola penempatan yang dipelajari dari template. Buat peta penempatan seluruh deck sebelum membangun, lalu ikuti peta itu.


## Elemen konteks wajib

Cover wajib punya elemen hero topik yang langsung dikenali. Slide isi wajib punya ikon, ilustrasi, foto, atau simbol yang terikat pada konsep slide itu. Bila template hanya menyediakan stok generik, buat elemen se-tipe dan se-gaya, misalnya raster transparan bertekstur untuk template ilustratif. Elemen konteks harus utuh terlihat, tidak menutup teks, dan tercatat di manifest `CONTEXT-ELEMENTS`.


## Opsi ikon/elemen sebelum bangun

Konfirmasi awal wajib menanyakan mode ikon/elemen: pertahankan ikon/elemen template yang relevan, atau buat elemen konteks baru. Bila template generik atau elemennya tidak nyambung topik, rekomendasikan elemen konteks baru.


## Kerja bertahap dengan persetujuan

Urutan wajib: analisis template → topik/draf materi → mode ikon/elemen → mode layout → slide tes → bangun penuh → audit. Berhenti di tiap gerbang sampai pengguna menyetujui atau mengubah keputusan tahap itu.


## Font lock wajib

Nama font di PPTX saja tidak cukup. Font template asli wajib terpasang di mesin render sebelum PDF dibuat. Bila font tertanam di PPTX, ekstrak dan pakai font itu. Audit PDF final wajib memeriksa daftar font; font pengganti = gagal kecuali pengguna menyetujui substitusi.
