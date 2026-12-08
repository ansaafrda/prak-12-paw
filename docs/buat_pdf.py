"""Bangun 124140121_TUGAS3_PEMWEB.pdf — Laporan Praktikum 12 Bagian 4 No 4.

Gaya dokumen mengikuti Lembar Hands-on P12 (kop prodi, tabel identitas,
bagian per tingkat, bukti berupa kode/query + hasil + tangkapan layar).
Jalankan dari folder prak-12-paw:  .venv/bin/python docs/buat_pdf.py
Butuh docs/docs-krs.png, docs/docs-resep.png, docs/web-uts.png
(lihat docs/screenshot.py).
"""
import os
from fpdf import FPDF

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "https://github.com/ansaafrda/prak-12-paw"

COMMIT = {
    "B1-1": ("2f79b13", "buat basis data krs_124140121, jalankan schema.sql dan seed.sql"),
    "B1-2": ("c785a99", "tambah Annisa Afrida ke mahasiswa dan 3 mata kuliah ke KRS"),
    "B1-3": ("6919cd7", "query KRS lengkap semester 3 dengan JOIN tiga tabel"),
    "B1-4": ("9fafb85", "total SKS per mahasiswa di atas 6, GROUP BY dan HAVING"),
    "B2-1": ("2034cdf", "lengkapi database.py (get_db) dan model Matkul"),
    "B2-2": ("0fac6fb", "coba.py mencetak matkul ber-SKS 3 urut nama"),
    "B2-3": ("9b22bfe", "tambah satu matkul, jalankan dua kali, data tetap ada"),
    "B2-4": ("0b25dfb", "hapus db.commit, jalankan lagi, data tidak tersimpan"),
    "B3-1": ("73fad53", "inisialisasi Alembic, migrasi pertama tabel matkul"),
    "B3-2": ("0176526", "tambah kolom deskripsi, migrasi, upgrade head"),
    "B3-3": ("2485972", "GET dan POST /matkul dari PostgreSQL (+ PUT/DELETE 404)"),
    "B3-4": ("bf1fe3f", "tambah lewat API, restart server, data masih ada"),
    "B4-1": ("3d7952d", "rancang tabel kategori dan item tema UTS"),
    "B4-2": ("838861c", "API resep FastAPI + SQLAlchemy + migrasi Alembic (CRUD)"),
    "B4-3": ("a4c468f", "website UTS memakai fetch ke API, bukan localStorage"),
    "B4-4": ("(dokumen ini)", "laporan PDF 124140121_TUGAS3_PEMWEB.pdf"),
}


class PDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            self.set_font("Helvetica", "B", 11)
            self.cell(0, 6, "Program Studi Teknik Informatika", align="C", new_x="LMARGIN", new_y="NEXT")
            self.cell(0, 6, "Institut Teknologi Sumatera", align="C", new_x="LMARGIN", new_y="NEXT")
            self.set_font("Helvetica", "", 10)
            self.cell(0, 6, "IF25-22014 PENGEMBANGAN APLIKASI WEB", align="C", new_x="LMARGIN", new_y="NEXT")
            self.line(10, self.get_y() + 1, 200, self.get_y() + 1)
            self.ln(4)
        else:
            self.set_font("Helvetica", "I", 8)
            self.cell(0, 6, "Laporan Praktikum 12 - Basis Data PostgreSQL - Annisa Afrida (124140121)", align="C", new_x="LMARGIN", new_y="NEXT")
            self.line(10, self.get_y() + 1, 200, self.get_y() + 1)
            self.ln(3)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.cell(0, 10, f"Halaman {self.page_no()}/{{nb}}", align="C")

    def judul_bagian(self, teks):
        self.set_font("Helvetica", "B", 12)
        self.set_fill_color(220, 230, 245)
        self.cell(0, 8, teks, fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def subjudul(self, teks):
        self.set_font("Helvetica", "B", 11)
        self.cell(0, 7, teks, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def paragraf(self, teks):
        self.set_font("Helvetica", "", 10)
        self.multi_cell(0, 5.5, teks)
        self.ln(1)

    def kode(self, teks):
        self.set_font("Courier", "", 8.5)
        self.set_fill_color(245, 245, 245)
        self.multi_cell(0, 4.5, teks, fill=True)
        self.ln(2)

    def gambar(self, path, lebar=180):
        if os.path.exists(path):
            self.image(path, w=lebar)
            self.ln(2)
        else:
            self.set_font("Helvetica", "I", 9)
            self.cell(0, 6, f"(tangkapan layar belum tersedia: {os.path.basename(path)})", new_x="LMARGIN", new_y="NEXT")
            self.ln(2)


pdf = PDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

pdf.set_font("Helvetica", "B", 14)
pdf.cell(0, 9, "Basis Data PostgreSQL", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.set_font("Helvetica", "", 11)
pdf.cell(0, 7, "Laporan Tugas Praktikum Minggu 12 (TUGAS3_PEMWEB)", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.ln(3)

# Tabel identitas
pdf.set_font("Helvetica", "B", 10)
identitas = [
    ("Nama", "Annisa Afrida"),
    ("NIM", "124140121"),
    ("Nilai A", "1 (digit terakhir NIM)"),
    ("Nilai B", "2 (digit kedua dari belakang NIM)"),
    ("Mata kuliah", "IF25-22014 Pengembangan Aplikasi Web"),
    ("Repositori", REPO),
    ("Basis data", "krs_124140121 di PostgreSQL 16 (pengguna annisa)"),
    ("Tanggal", "9 Desember 2026"),
]
for k, v in identitas:
    pdf.cell(35, 6, k, border=1)
    pdf.cell(0, 6, v, border=1, new_x="LMARGIN", new_y="NEXT")
pdf.ln(3)
pdf.paragraf(
    "Laporan ini merangkum kerja Praktikum 12: basis data KRS di PostgreSQL, "
    "SQLAlchemy, migrasi Alembic, API FastAPI yang membaca data dari basis data "
    "(bukan lagi list Python), dan studi kasus website UTS (Resep Masakan Nusantara) "
    "yang datanya dipindah dari localStorage ke PostgreSQL. Password basis data "
    "hanya ada di berkas .env dan tidak pernah di-commit ke GitHub. Setiap soal "
    "punya commit sendiri; daftar commit ada di akhir laporan."
)

# ---------------- Bagian 1 ----------------
pdf.judul_bagian("Bagian 1: Basis Data di Aplikasi Web dan PostgreSQL")
pdf.subjudul("1. Buat basis data krs_124140121, jalankan schema.sql dan seed.sql")
pdf.paragraf(
    "Perintah: CREATE DATABASE krs_124140121 OWNER annisa; lalu "
    "psql -d krs_124140121 -f schema.sql dan -f seed.sql. Hasil: tiga tabel "
    "(mahasiswa, matkul, krs), 3 mahasiswa (Rani, Bima, Sari), 5 mata kuliah, "
    "6 baris KRS. Commit B1-1."
)
pdf.subjudul("2. Tambahkan diri sendiri ke mahasiswa, lalu ambil tiga mata kuliah")
pdf.kode(
    "INSERT INTO mahasiswa (nim, nama) VALUES ('124140121', 'Annisa Afrida');\n"
    "INSERT INTO krs (mahasiswa_id, matkul_id, semester)\n"
    "SELECT m.id, k.id, 3 FROM mahasiswa m, matkul k\n"
    "WHERE m.nim = '124140121'\n"
    "  AND k.kode IN ('IF25-22014', 'IF25-22017', 'IF25-21012');"
)
pdf.paragraf(
    "Hasil: Annisa Afrida (id 4) mengambil Pengembangan Aplikasi Web, "
    "Pengembangan Aplikasi Mobile, dan Basis Data, masing-masing 3 SKS. Commit B1-2."
)
pdf.subjudul("3. KRS lengkap semester 3 dengan JOIN tiga tabel")
pdf.kode(
    "SELECT m.nama AS mahasiswa, k.nama AS matkul, k.sks\n"
    "FROM krs r\n"
    "JOIN mahasiswa m ON m.id = r.mahasiswa_id\n"
    "JOIN matkul k ON k.id = r.matkul_id\n"
    "WHERE r.semester = 3 ORDER BY m.nama, k.nama;"
)
pdf.paragraf("Hasil: 9 baris - Annisa 3, Rani 3, Bima 2, Sari 1 mata kuliah. Commit B1-3.")
pdf.subjudul("4. Total SKS per mahasiswa di atas 6 (GROUP BY dan HAVING)")
pdf.kode(
    "SELECT m.nama AS mahasiswa, SUM(k.sks) AS total_sks\n"
    "FROM krs r JOIN mahasiswa m ON m.id = r.mahasiswa_id\n"
    "JOIN matkul k ON k.id = r.matkul_id\n"
    "WHERE r.semester = 3 GROUP BY m.nama\n"
    "HAVING SUM(k.sks) > 6 ORDER BY total_sks DESC, m.nama;"
)
pdf.paragraf("Hasil: Annisa Afrida 9 SKS, Rani 9 SKS. Bima (6) dan Sari (3) tidak tampil. Commit B1-4.")

# ---------------- Bagian 2 ----------------
pdf.judul_bagian("Bagian 2: SQLAlchemy - Tabel Menjadi Class")
pdf.subjudul("1. Lengkapi database.py dan model Matkul")
pdf.paragraf(
    "database.py: engine dari DATABASE_URL di .env, class Base(DeclarativeBase), "
    "dan get_db() yang membuka Session(engine), yield, lalu menutupnya. "
    "models.py: class Matkul(Base) dengan kolom id, kode (VARCHAR(12), UNIQUE), "
    "nama (TEXT), sks (INT, CHECK 1-6). Uji: query semua matkul berhasil, 5 baris. Commit B2-1."
)
pdf.subjudul("2. coba.py mencetak mata kuliah ber-SKS 3 urut nama")
pdf.kode(
    "db.query(Matkul).filter(Matkul.sks == 3).order_by(Matkul.nama).all()\n"
    "# Hasil: Basis Data, Jaringan Komputer,\n"
    "#        Pengembangan Aplikasi Mobile, Pengembangan Aplikasi Web"
)
pdf.subjudul("3. Tambahkan satu mata kuliah, jalankan dua kali")
pdf.paragraf(
    "coba.py menambah IF25-21040 Rekayasa Perangkat Lunak (3 SKS) lalu commit. "
    "Jalankan pertama: 'Ditambahkan'. Jalankan kedua: 'Sudah ada (tidak diduplikasi)' "
    "dan daftar tetap 5 mata kuliah ber-SKS 3. Data tetap ada karena sudah tersimpan "
    "di PostgreSQL lewat db.commit(), bukan di list Python; kode UNIQUE mencegah "
    "duplikat. Cek di psql: 1 baris IF25-21040. Commit B2-3."
)
pdf.subjudul("4. Hapus db.commit(), jalankan lagi")
pdf.paragraf(
    "coba_tanpa_commit.py menambah IF25-21030 Kecerdasan Buatan tanpa commit. "
    "Di dalam sesi, baris itu terlihat pada hasil query. Setelah sesi ditutup, "
    "cek di psql: 0 baris. Kesimpulan: db.add() hanya menyimpan sementara di sesi; "
    "tanpa db.commit(), perubahan dibuang (rollback). Commit B2-4."
)

# ---------------- Bagian 3 ----------------
pdf.judul_bagian("Bagian 3: Alembic dan Akses PostgreSQL dari FastAPI")
pdf.subjudul("1. Inisialisasi Alembic dan migrasi pertama untuk tabel matkul")
pdf.paragraf(
    "alembic init alembic, lalu env.py diarahkan ke Base.metadata dari models.py "
    "dan DATABASE_URL dari .env. Migrasi pertama a448117702ce 'buat tabel matkul' "
    "dibuat dengan autogenerate, lalu dibaca dan disesuaikan: perintah drop_table "
    "mahasiswa/krs hasil autogenerate saya hapus, karena kedua tabel itu dibuat "
    "lewat schema.sql. Karena tabel sudah ada, migrasi ditandai selesai dengan "
    "alembic stamp head. alembic check: No new upgrade operations detected. Commit B3-1."
)
pdf.subjudul("2. Tambahkan kolom deskripsi, buat migrasi, baca berkasnya, lalu upgrade")
pdf.kode(
    "# app/alembic/versions/affd94cb4e5e_tambah_kolom_deskripsi_ke_matkul.py\n"
    "def upgrade():\n"
    "    op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))\n\n"
    "def downgrade():\n"
    "    op.drop_column('matkul', 'deskripsi')"
)
pdf.paragraf(
    "Setelah alembic upgrade head, head menjadi affd94cb4e5e dan psql \\d matkul "
    "menunjukkan kolom deskripsi (text, boleh kosong). Commit B3-2."
)
pdf.subjudul("3. Ganti list di API P11 dengan GET dan POST /matkul dari PostgreSQL")
pdf.paragraf(
    "app/main.py: semua endpoint memakai Depends(get_db) dan db.query(Matkul). "
    "GET /matkul (filter sks, batas bawaan 6 = 5 + A), GET /matkul/{kode} (404 bila "
    "tidak ada), POST /matkul (201; 409 bila kode sudah ada), PUT dan DELETE "
    "(404 bila kode tidak ada; DELETE 204). Uji curl: 16 pemeriksaan, semua lolos, "
    "termasuk 422 untuk sks=tiga dan CORS untuk Origin http://localhost:3000. Commit B3-3."
)
pdf.subjudul("4. Tambah lewat /docs, matikan server, nyalakan lagi, buktikan data masih ada")
pdf.paragraf(
    "POST /matkul IF25-21030 Kecerdasan Buatan lewat API (seperti Execute di /docs): "
    "HTTP 201, dan psql menunjukkan 1 baris. Server dimatikan (curl: connection "
    "refused), lalu dinyalakan lagi. GET /matkul setelah restart tetap menampilkan "
    "IF25-21030 (id 9), dan psql tetap menunjukkan 1 baris. Di P11 data seperti ini "
    "akan hilang karena hanya ada di list Python. Commit B3-4."
)
pdf.subjudul("Tangkapan /docs API KRS")
pdf.gambar(os.path.join(ROOT, "docs", "docs-krs.png"))

# ---------------- Bagian 4 ----------------
pdf.judul_bagian("Bagian 4: Studi Kasus - Website UTS dengan PostgreSQL")
pdf.subjudul("1. Rancang tabel kategori dan item sesuai tema UTS")
pdf.paragraf(
    "Tema UTS: Resep Masakan Nusantara (12 resep dari koleksi.json). Kategori yang "
    "tadinya teks bebas di tiap resep dijadikan tabel sendiri supaya konsisten."
)
pdf.kode(
    "kategori: id SERIAL PK, nama VARCHAR(50) UNIQUE NOT NULL, deskripsi TEXT\n"
    "item:     id SERIAL PK, judul VARCHAR(100) UNIQUE NOT NULL,\n"
    "          kategori_id INT NOT NULL REFERENCES kategori(id) ON DELETE RESTRICT,\n"
    "          daerah_asal VARCHAR(100) NOT NULL,\n"
    "          waktu_masak INT NOT NULL CHECK (waktu_masak > 0),\n"
    "          tingkat_kesulitan VARCHAR(10) NOT NULL\n"
    "            CHECK (tingkat_kesulitan IN ('mudah','sedang','sulit'))"
)
pdf.paragraf(
    "Satu kategori punya banyak resep; satu resep punya tepat satu kategori. "
    "Isi awal: 4 kategori (Makanan Utama, Kudapan, Sambal, Minuman). Commit B4-1."
)
pdf.subjudul("Diagram tabel")
# Gambar diagram sederhana: dua kotak + panah relasi.
# Pindah ke halaman baru bila sisa ruang tidak cukup untuk kedua kotak.
if pdf.get_y() > 190:
    pdf.add_page()
x0, y0 = 25, pdf.get_y() + 2
w, h = 70, 42
pdf.set_font("Helvetica", "B", 10)
pdf.set_fill_color(220, 230, 245)
pdf.rect(x0, y0, w, h, style="DF")
pdf.set_xy(x0, y0 + 2)
pdf.cell(w, 6, "kategori", align="C")
pdf.set_font("Helvetica", "", 9)
for i, t in enumerate(["id SERIAL PK", "nama VARCHAR(50) UNIQUE", "deskripsi TEXT"]):
    pdf.set_xy(x0 + 3, y0 + 10 + i * 6)
    pdf.cell(w - 6, 5, t)
x1 = 115
pdf.set_fill_color(220, 245, 220)
pdf.rect(x1, y0, w, h, style="DF")
pdf.set_font("Helvetica", "B", 10)
pdf.set_xy(x1, y0 + 2)
pdf.cell(w, 6, "item", align="C")
pdf.set_font("Helvetica", "", 9)
for i, t in enumerate(["id SERIAL PK", "judul VARCHAR(100) UNIQUE", "kategori_id INT FK -> kategori.id", "daerah_asal VARCHAR(100)", "waktu_masak INT > 0", "tingkat_kesulitan"]):
    pdf.set_xy(x1 + 3, y0 + 10 + i * 5)
    pdf.cell(w - 6, 5, t)
pdf.set_xy(x0, y0 + h + 2)
pdf.set_font("Helvetica", "", 9)
pdf.cell(0, 6, "Relasi: satu kategori (1) mempunyai banyak item (n).", new_x="LMARGIN", new_y="NEXT")
pdf.ln(4)

pdf.subjudul("2. Bangun API FastAPI dengan SQLAlchemy dan migrasi Alembic")
pdf.paragraf(
    "uts-api/: model Kategori dan Item, seed_resep.py (4 kategori, 12 resep, boleh "
    "dijalankan dua kali), migrasi Alembic b27a18a7a369 'buat tabel kategori dan item' "
    "dengan tabel versi sendiri (alembic_version_resep) supaya tidak bentrok dengan "
    "Alembic API KRS. Endpoint: GET/POST /kategori, GET/POST/PUT/DELETE /item. "
    "Uji: GET /item menampilkan 12 resep; POST Gudeg 201 lalu 409 saat duplikat; "
    "422 untuk tingkat_kesulitan 'gampang'; PUT/DELETE 404 untuk id 999; setelah "
    "hapus, kembali 12 item. Commit B4-2."
)
pdf.subjudul("Tangkapan /docs API Resep")
pdf.gambar(os.path.join(ROOT, "docs", "docs-resep.png"))
pdf.subjudul("3. Website UTS memakai fetch ke API, tidak lagi localStorage")
pdf.paragraf(
    "uts-web/KoleksiProvider.jsx: useEffect fetch GET /item dan GET /kategori; "
    "tambah() POST /item; hapus() DELETE /item/{id}. Tambah.jsx: simpan() menunggu "
    "POST selesai dan menampilkan galat API (mis. 409) sebelum pindah halaman. "
    "Pemetaan nama: form 'Makanan' menjadi 'Makanan Utama', 'tinggi' menjadi 'sulit'. "
    "Uji: npm run build berhasil; bundle hasil build mengandung 127.0.0.1:8001 dan "
    "tidak lagi mengandung kunci localStorage lama; vite preview di localhost:5173 "
    "membalas 200; CORS API mengizinkan Origin http://localhost:5173. Commit B4-3."
)
pdf.subjudul("Tangkapan website UTS (halaman koleksi, data dari API)")
pdf.gambar(os.path.join(ROOT, "docs", "web-uts.png"))
pdf.subjudul("4. Dokumen ini")
pdf.paragraf(
    "Berkas ini (124140121_TUGAS3_PEMWEB.pdf) berisi tautan repo, diagram tabel, "
    "tangkapan /docs, dan bukti data setelah restart di atas. Commit B4-4."
)

# ---------------- Daftar commit ----------------
pdf.judul_bagian("Daftar Commit (satu commit per soal)")
pdf.set_font("Helvetica", "", 9)
for kunci, (sha, pesan) in COMMIT.items():
    pdf.set_font("Helvetica", "B", 9)
    pdf.cell(14, 5, kunci)
    pdf.set_font("Helvetica", "", 9)
    pdf.cell(0, 5, f"{sha} - {pesan}", new_x="LMARGIN", new_y="NEXT")
pdf.ln(2)
pdf.set_font("Helvetica", "", 9)
pdf.multi_cell(0, 5, f"Tautan lengkap tiap commit: {REPO}/commit/<sha-lengkap>. "
    "SHA lengkap tiap commit tercantum di jawaban tugas di portal "
    "(https://kuliah.mhabibalgifari.web.id/sesi/58).")
pdf.ln(3)
pdf.paragraf(
    "Kesimpulan: data KRS dan data resep UTS sekarang tinggal di PostgreSQL. "
    "API FastAPI menjadi satu-satunya pintu ke data, SQLAlchemy memetakan tabel "
    "menjadi class, Alembic mencatat setiap perubahan skema, dan website UTS "
    "menampilkan data yang sama di laptop mana pun karena dibaca dari server."
)

out = os.path.join(ROOT, "124140121_TUGAS3_PEMWEB.pdf")
pdf.output(out)
print("disimpan:", out)
