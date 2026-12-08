-- schema_resep.sql — Bagian 4 No 1: rancangan tabel untuk website UTS
-- Tema UTS: Resep Masakan Nusantara (Annisa Afrida, NIM 124140121).
-- Data asal: app/public/data/koleksi.json di repo uts-paw (12 resep).
-- Dijalankan lewat migrasi Alembic di uts-api/ (bukan langsung di psql),
-- tetapi DDL-nya sama dan bisa dijalankan manual bila perlu.

CREATE TABLE kategori (
  id SERIAL PRIMARY KEY,
  nama VARCHAR(50) UNIQUE NOT NULL,
  deskripsi TEXT
);

CREATE TABLE item (
  id SERIAL PRIMARY KEY,
  judul VARCHAR(100) UNIQUE NOT NULL,
  kategori_id INT NOT NULL REFERENCES kategori(id) ON DELETE RESTRICT,
  daerah_asal VARCHAR(100) NOT NULL,
  waktu_masak INT NOT NULL CHECK (waktu_masak > 0),
  tingkat_kesulitan VARCHAR(10) NOT NULL
    CHECK (tingkat_kesulitan IN ('mudah', 'sedang', 'sulit'))
);
