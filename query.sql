-- query.sql — Praktikum 12, Annisa Afrida (NIM 124140121, A = 1, B = 2)
-- Basis data: krs_124140121. Jalankan: psql -h localhost -U annisa -d krs_124140121 -f query.sql
-- Semua query di bawah sudah dijalankan di psql; hasilnya ada di docs/.

-- Bagian 1 No 2: tambahkan diri sendiri ke tabel mahasiswa,
-- lalu ambil tiga mata kuliah lewat INSERT ke krs (semester 3).
INSERT INTO mahasiswa (nim, nama) VALUES ('124140121', 'Annisa Afrida');
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, k.id, 3 FROM mahasiswa m, matkul k
WHERE m.nim = '124140121'
  AND k.kode IN ('IF25-22014', 'IF25-22017', 'IF25-21012');

-- Bagian 1 No 3: KRS lengkap semester 3 dengan JOIN tiga tabel
-- (mahasiswa - krs - matkul): nama mahasiswa, nama mata kuliah, SKS.
SELECT m.nama AS mahasiswa, k.nama AS matkul, k.sks
FROM krs r
JOIN mahasiswa m ON m.id = r.mahasiswa_id
JOIN matkul k ON k.id = r.matkul_id
WHERE r.semester = 3
ORDER BY m.nama, k.nama;

-- Bagian 1 No 4: total SKS per mahasiswa (semester 3) yang di atas 6,
-- dengan GROUP BY dan HAVING.
SELECT m.nama AS mahasiswa, SUM(k.sks) AS total_sks
FROM krs r
JOIN mahasiswa m ON m.id = r.mahasiswa_id
JOIN matkul k ON k.id = r.matkul_id
WHERE r.semester = 3
GROUP BY m.nama
HAVING SUM(k.sks) > 6
ORDER BY total_sks DESC, m.nama;
