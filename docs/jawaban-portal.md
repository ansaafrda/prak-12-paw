# Draf jawaban Tugas Praktikum Minggu 12 (portal sesi/58)

Repo: https://github.com/ansaafrda/prak-12-paw — satu commit per soal.
Diisi sebagai draf di tab, TIDAK dikirim tanpa perintah Annisa.

## Bagian 1 No 1
Saya membuat basis data krs_124140121 di PostgreSQL 16 (pengguna annisa), lalu menjalankan schema.sql dan seed.sql dari starter P12. Hasilnya tiga tabel (mahasiswa, matkul, krs) dengan 3 mahasiswa, 5 mata kuliah, dan 6 baris KRS. Commit: https://github.com/ansaafrda/prak-12-paw/commit/2f79b137c719a8c5ec3b7768aa55e27cc2eeaaa9

## Bagian 1 No 2
Saya menambahkan diri saya ke tabel mahasiswa (NIM 124140121, Annisa Afrida), lalu mengambil tiga mata kuliah lewat INSERT ke krs semester 3: Pengembangan Aplikasi Web, Pengembangan Aplikasi Mobile, dan Basis Data. Query lengkapnya ada di query.sql. Commit: https://github.com/ansaafrda/prak-12-paw/commit/c785a99cbce4922bd32ffa8e0c95c55c3fad3827

## Bagian 1 No 3
Saya menulis query KRS lengkap semester 3 dengan JOIN tiga tabel (mahasiswa - krs - matkul) untuk menampilkan nama mahasiswa, nama mata kuliah, dan SKS. Hasilnya 9 baris: Annisa 3, Rani 3, Bima 2, Sari 1 mata kuliah. Query ada di query.sql. Commit: https://github.com/ansaafrda/prak-12-paw/commit/6919cd7d920d43fb32cf1e9385831ee702e37770

## Bagian 1 No 4
Saya menghitung total SKS per mahasiswa semester 3 dengan GROUP BY nama dan HAVING SUM(sks) > 6. Hasilnya hanya Annisa Afrida (9 SKS) dan Rani (9 SKS); Bima (6) dan Sari (3) tidak tampil. Query ada di query.sql. Commit: https://github.com/ansaafrda/prak-12-paw/commit/9fafb852261d8c814a50a910cb7487a6ddb8c9bf

## Bagian 2 No 1
Saya melengkapi database.py (engine dari DATABASE_URL di .env, class Base, dan get_db() yang membuka Session lalu menutupnya) serta model Matkul di models.py (id, kode VARCHAR(12) UNIQUE, nama TEXT, sks INT dengan CHECK 1-6). Uji query berhasil membaca 5 mata kuliah. Commit: https://github.com/ansaafrda/prak-12-paw/commit/2034cdf72695c0484ec8c9367c2d35740fe6b09a

## Bagian 2 No 2
Saya menulis coba.py yang mencetak mata kuliah ber-SKS 3 urut nama: Basis Data, Jaringan Komputer, Pengembangan Aplikasi Mobile, Pengembangan Aplikasi Web. Query-nya memakai filter sks == 3 dan order_by nama. Commit: https://github.com/ansaafrda/prak-12-paw/commit/0fac6fb30dc4f9363892ed5605f517af3073817b

## Bagian 2 No 3
Saya menambahkan IF25-21040 Rekayasa Perangkat Lunak (3 SKS) di coba.py lalu menjalankannya dua kali. Jalankan pertama menambah dan commit; jalankan kedua menemukannya sudah ada sehingga tidak diduplikasi. Data tetap ada karena sudah tersimpan di PostgreSQL lewat db.commit(), bukan di list Python. Commit: https://github.com/ansaafrda/prak-12-paw/commit/9b22bfe57a4f1c516a0939b492050637297e6764

## Bagian 2 No 4
Saya menghapus baris db.commit() di coba_tanpa_commit.py lalu menjalankannya lagi untuk menambah IF25-21030 Kecerdasan Buatan. Di dalam sesi baris itu terlihat, tetapi setelah sesi ditutup, cek di psql menunjukkan 0 baris. Jadi db.add() hanya menyimpan sementara di sesi; tanpa commit, perubahan dibuang. Commit: https://github.com/ansaafrda/prak-12-paw/commit/0b25dfb38bf3dd5639e0caa7a2a006bb2077ec4c

## Bagian 3 No 1
Saya menginisialisasi Alembic di folder app/ dan membuat migrasi pertama a448117702ce untuk tabel matkul dengan autogenerate. Berkas migrasinya saya baca dan sesuaikan (perintah drop_table mahasiswa/krs saya hapus, karena dibuat lewat schema.sql), lalu saya tandai selesai dengan alembic stamp head karena tabel sudah ada. Commit: https://github.com/ansaafrda/prak-12-paw/commit/73fad538bbe2142349f07cd7325d27491edf4865

## Bagian 3 No 2
Saya menambahkan kolom deskripsi (TEXT, boleh kosong) ke model Matkul, lalu membuat migrasi affd94cb4e5e dengan autogenerate. Isi berkasnya: upgrade() memakai op.add_column('matkul', Column('deskripsi', Text())), downgrade() memakai drop_column. Setelah alembic upgrade head, head menjadi affd94cb4e5e dan psql menunjukkan kolom deskripsi sudah ada. Commit: https://github.com/ansaafrda/prak-12-paw/commit/01765268ef98e93aaa63b92472abe5498974c10d

## Bagian 3 No 3
Saya mengganti list Python di API P11 dengan PostgreSQL di app/main.py: GET /matkul (filter sks, batas bawaan 6 = 5 + A), GET /matkul/{kode} 404 bila tidak ada, POST /matkul 201 dan 409 bila kode sudah ada, plus PUT dan DELETE dengan 404 bila kode tidak ditemukan. Semua memakai Depends(get_db). Commit: https://github.com/ansaafrda/prak-12-paw/commit/2485972152bf21878c561662e21da6dce44f0d0a

## Bagian 3 No 4
Saya menambah IF25-21030 Kecerdasan Buatan lewat API (seperti Execute POST di /docs): HTTP 201 dan psql menunjukkan 1 baris. Lalu server saya matikan (curl: connection refused) dan nyalakan lagi; GET /matkul tetap menampilkan IF25-21030 dan psql tetap menunjukkan 1 baris. Jadi data tetap ada karena POST melakukan db.commit() ke PostgreSQL. Commit: https://github.com/ansaafrda/prak-12-paw/commit/bf1fe3ff0c665f1f9d0d2e9da05080740bd66c54

## Bagian 4 No 1
Saya merancang dua tabel untuk tema UTS Resep Masakan Nusantara. Tabel kategori: id SERIAL PK, nama VARCHAR(50) UNIQUE NOT NULL, deskripsi TEXT. Tabel item: id SERIAL PK, judul VARCHAR(100) UNIQUE NOT NULL, kategori_id INT REFERENCES kategori(id) ON DELETE RESTRICT, daerah_asal VARCHAR(100) NOT NULL, waktu_masak INT CHECK > 0, tingkat_kesulitan CHECK IN ('mudah','sedang','sulit'). Satu kategori punya banyak resep. Commit: https://github.com/ansaafrda/prak-12-paw/commit/3d7952d3314458ca8b89e2d03c5a2aa959461166

## Bagian 4 No 2
Saya membangun API resep di uts-api/ dengan SQLAlchemy dan migrasi Alembic b27a18a7a369 (tabel versi sendiri alembic_version_resep): GET/POST /kategori dan GET/POST/PUT/DELETE /item. Seed: 4 kategori dan 12 resep dari koleksi.json UTS. Uji: POST Gudeg 201 lalu 409 saat duplikat, 422 untuk tingkat 'gampang', PUT/DELETE 404 untuk id 999. Commit: https://github.com/ansaafrda/prak-12-paw/commit/838861c7f0b502e1c8bf190661322ba61e3a21bd

## Bagian 4 No 3
Website UTS sekarang memakai fetch ke API: KoleksiProvider.jsx memanggil GET /item dan GET /kategori, tambah() POST /item, hapus() DELETE /item/{id}; tidak lagi memakai localStorage dan koleksi.json. Tambah.jsx menunggu POST selesai dan menampilkan galat API (mis. 409) sebelum pindah halaman. Uji: npm run build berhasil, bundle mengandung alamat API, dan CORS mengizinkan Origin http://localhost:5173. Commit: https://github.com/ansaafrda/prak-12-paw/commit/a4c468ff731fc5a535f7e4eb4cf73f14f53ded66

## Bagian 4 No 4
Saya mengumpulkan berkas 124140121_TUGAS3_PEMWEB.pdf (terlampir di kolom Lampiran dan ada di repo): berisi tautan repo, diagram tabel kategori-item, tangkapan /docs API KRS dan API Resep, tangkapan website UTS, dan bukti data tetap ada setelah restart server. PDF ini dibuat sama persis dengan template Lembar Hands-on Pertemuan 12 (margin, logo ITERA dan Diktisaintek Berdampak, font Poppins, Open Sans, JetBrains Mono). Commit: https://github.com/ansaafrda/prak-12-paw/commit/782caad3ee61899bf033b40331c3365459f59ea4
