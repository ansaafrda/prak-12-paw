# Praktikum 12 — Basis Data PostgreSQL

**Annisa Afrida — NIM 124140121** · IF25-22014 Pengembangan Aplikasi Web,
Teknik Informatika ITERA

Repo latihan pribadi untuk Tugas Praktikum Minggu 12 di
https://kuliah.mhabibalgifari.web.id/sesi/58 (deadline 10 Des 2026).
Dibuat dari starter code
https://github.com/informatika-itera/IF25-22014-Pengembangan-Aplikasi-Web
(folder `02 Hands-on/P12 - PostgreSQL - Hands-on/starter`), dengan studi kasus
website UTS dari https://github.com/ansaafrda/uts-paw (Resep Masakan Nusantara).

- **A = 1** (digit terakhir NIM), **B = 2** (digit kedua dari belakang).
- Basis data: `krs_124140121` di PostgreSQL 16, pengguna `annisa`.
- Password basis data hanya ada di `.env` (tidak pernah di-commit).

## Isi repo

| Bagian | Isi |
|---|---|
| `schema.sql`, `seed.sql` | Tabel `mahasiswa`, `matkul`, `krs` + data awal |
| `query.sql` | Semua query Bagian 1 (INSERT, JOIN, GROUP BY/HAVING) |
| `app/` | API KRS dengan SQLAlchemy + Alembic (Bagian 2-3) |
| `uts-api/` | API resep UTS: tabel `kategori` dan `item` (Bagian 4) |
| `uts-web/` | `KoleksiProvider.jsx` UTS yang memakai `fetch` ke API (Bagian 4) |
| `docs/` | Bukti uji (log `psql`, `curl`, dan hasil tiap soal) |
| `124140121_TUGAS3_PEMWEB.pdf` | Laporan Bagian 4 no. 4 |

Setiap soal punya commit sendiri; tautan commit tiap soal ada di jawaban
tugas di portal. Daftar commit: B1-1 `2f79b13`, B1-2 `c785a99`, B1-3 `6919cd7`,
B1-4 `9fafb85`, B2-1 `2034cdf`, B2-2 `0fac6fb`, B2-3 `9b22bfe`, B2-4 `0b25dfb`,
B3-1 `73fad53`, B3-2 `0176526`, B3-3 `2485972`, B3-4 `bf1fe3f`, B4-1 `3d7952d`,
B4-2 `838861c`, B4-3 `a4c468f`, B4-4 `07ad035` (tautan lengkap:
https://github.com/ansaafrda/prak-12-paw/commit/&lt;sha&gt;).

## Menjalankan

```bash
# 1. Basis data (PostgreSQL 16 sudah menyala di localhost:5432)
sudo -u postgres psql -c "CREATE ROLE annisa LOGIN PASSWORD '<isi-sendiri>';"
sudo -u postgres psql -c "CREATE DATABASE krs_124140121 OWNER annisa;"
psql -h localhost -U annisa -d krs_124140121 -f schema.sql
psql -h localhost -U annisa -d krs_124140121 -f seed.sql

# 2. API KRS
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # isi DATABASE_URL dengan password sendiri
cd app && fastapi dev main.py   # http://127.0.0.1:8000/docs

# 3. API resep UTS (Bagian 4)
cd uts-api && fastapi dev main.py --port 8001
```

Data sekarang tersimpan di PostgreSQL dan tetap ada setelah server
dimatikan lalu dinyalakan lagi (dibuktikan di Bagian 3 no. 4).
