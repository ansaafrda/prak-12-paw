"""Bangun 124140121_TUGAS3_PEMWEB.pdf - Laporan Praktikum 12 Bagian 4 No 4.

Dokumen ini memakai TEMPLATE Lembar Hands-on P12 persis:
kop prodi + logo ITERA (diambil dari Lembar Hands-on P12.pdf),
blok judul hitam, tabel identitas, kotak Aturan, judul Tingkat dengan
garis emas, kotak soal, dan bilah kaki emas.
Jalankan dari folder prak-12-paw:  .venv/bin/python docs/buat_pdf.py
Butuh docs/docs-krs.png, docs/docs-resep.png, docs/web-uts.png
(lihat docs/screenshot_chrome.py) dan logo di docs/logo-itera*.png.
"""
import os
from fpdf import FPDF

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
REPO = "https://github.com/ansaafrda/prak-12-paw"

EMAS = (198, 160, 50)
TAN = (245, 238, 221)
HITAM = (18, 18, 18)
MERAH = (200, 30, 30)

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
        self.set_font("Helvetica", "", 8)
        self.set_text_color(90, 90, 90)
        self.cell(0, 5, "Lembar Hands-on Pertemuan 12  Basis Data PostgreSQL", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(180, 180, 180)
        self.line(10, self.get_y(), 200, self.get_y())
        self.set_text_color(0, 0, 0)
        self.ln(3)

    def footer(self):
        # Bilah kaki emas seperti template.
        self.set_y(-14)
        self.set_fill_color(*EMAS)
        self.rect(10, self.get_y(), 190, 7, style="F")
        self.set_xy(10, self.get_y() + 1)
        self.set_font("Helvetica", "", 7.5)
        self.cell(150, 5, "Pengembangan Aplikasi Web, Teknik Informatika ITERA")
        self.cell(40, 5, f"Halaman {self.page_no()}", align="R")

    def tingkat(self, teks):
        self.ln(2)
        self.set_font("Helvetica", "B", 13)
        self.cell(0, 8, teks, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*EMAS)
        self.set_line_width(0.7)
        self.line(10, self.get_y(), 45, self.get_y())
        self.set_line_width(0.2)
        self.ln(3)

    def subcpmk(self, teks):
        self.set_font("Helvetica", "B", 8.5)
        self.cell(0, 5, teks, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def soal(self, judul, pertanyaan):
        self.set_font("Helvetica", "B", 11)
        self.cell(0, 7, judul, new_x="LMARGIN", new_y="NEXT")
        y0 = self.get_y()
        self.set_font("Helvetica", "", 10)
        # Kotak soal: ukur tinggi teks dulu lewat multi_cell di posisi sementara.
        x = self.get_x()
        self.set_xy(x + 3, y0 + 2)
        self.multi_cell(180, 5.5, pertanyaan)
        y1 = self.get_y() + 2
        self.set_draw_color(150, 150, 150)
        self.rect(10, y0, 190, y1 - y0)
        self.set_y(y1 + 1)

    def subjudul(self, teks):
        self.set_font("Helvetica", "B", 11)
        self.cell(0, 7, teks, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def jawaban_label(self):
        self.set_font("Helvetica", "B", 10)
        self.cell(0, 6, "Jawaban:", new_x="LMARGIN", new_y="NEXT")

    def paragraf(self, teks):
        self.set_font("Helvetica", "", 10)
        self.multi_cell(0, 5.5, teks)
        self.ln(1)

    def alasan(self, teks):
        self.set_font("Helvetica", "I", 10)
        self.multi_cell(0, 5.5, "Alasan: " + teks)
        self.ln(2)

    def kode(self, teks):
        self.set_font("Courier", "", 8.5)
        self.set_fill_color(245, 245, 245)
        self.multi_cell(0, 4.5, teks, fill=True)
        self.ln(2)

    def gambar(self, nama, lebar=180):
        path = os.path.join(DOCS, nama)
        if os.path.exists(path):
            self.image(path, w=lebar)
            self.ln(2)
        else:
            self.set_font("Helvetica", "I", 9)
            self.cell(0, 6, f"(tangkapan layar belum tersedia: {nama})", new_x="LMARGIN", new_y="NEXT")
            self.ln(2)

    def periksa(self):
        self.set_font("Helvetica", "B", 10)
        self.cell(0, 6, "Periksa berpasangan sebelum lanjut", new_x="LMARGIN", new_y="NEXT")
        self.paragraf(
            "Diperiksa sendiri dengan uji psql dan curl (bukti tiap soal ada di "
            "docs/ repo); tidak ada teman sebangku saat pengerjaan ini."
        )


pdf = PDF()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=18)
pdf.add_page()

# ---- Kop prodi + logo (seperti template) ----
y_kop = pdf.get_y()
pdf.image(os.path.join(DOCS, "logo-itera.png"), x=12, y=y_kop, w=20)
pdf.image(os.path.join(DOCS, "logo-itera-gray.png"), x=178, y=y_kop, w=20)
pdf.set_xy(35, y_kop + 4)
pdf.set_font("Helvetica", "B", 11)
pdf.cell(140, 6, "Program Studi Teknik Informatika", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(35)
pdf.set_font("Helvetica", "", 10)
pdf.cell(140, 6, "Institut Teknologi Sumatera", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.set_y(y_kop + 24)

# ---- Blok judul hitam ----
x0, y0 = 10, pdf.get_y()
h_blok = 34
pdf.set_fill_color(*HITAM)
pdf.rect(x0, y0, 190, h_blok, style="F")
pdf.set_fill_color(*MERAH)
pdf.rect(x0, y0, 3, h_blok, style="F")
pdf.set_xy(x0 + 7, y0 + 2)
pdf.set_text_color(*MERAH)
pdf.set_font("Helvetica", "B", 8)
pdf.cell(0, 5, "IF25-22014 PENGEMBANGAN APLIKASI WEB", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(x0 + 7)
pdf.set_text_color(255, 255, 255)
pdf.set_font("Helvetica", "B", 13)
pdf.cell(0, 7, "Lembar Hands-on Pertemuan 12", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(x0 + 7)
pdf.set_font("Helvetica", "B", 15)
pdf.cell(0, 8, "Basis Data PostgreSQL", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(x0 + 7)
pdf.set_font("Helvetica", "", 8)
pdf.set_text_color(210, 210, 210)
pdf.cell(0, 4, "Hands-on bertingkat untuk fase Hands-on (35 menit). Berkas awal: starter/.", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(x0 + 7)
pdf.set_font("Helvetica", "B", 8)
pdf.set_text_color(255, 255, 255)
pdf.cell(0, 4, "Tim Pengajar", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(x0 + 7)
pdf.set_font("Helvetica", "", 8)
pdf.set_text_color(210, 210, 210)
pdf.cell(0, 4, "Pengembangan Aplikasi Web. Tahun 2026", new_x="LMARGIN", new_y="NEXT")
pdf.set_text_color(0, 0, 0)
pdf.set_y(y0 + h_blok + 3)

# ---- Tabel identitas ----
def baris_identitas(kunci, nilai):
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(38, 6, kunci, border=1)
    pdf.set_font("Helvetica", "", 9.5)
    pdf.cell(0, 6, nilai, border=1, new_x="LMARGIN", new_y="NEXT")

pdf.set_fill_color(*EMAS)
pdf.set_font("Helvetica", "B", 9.5)
pdf.cell(38, 6, "Isi", border=1, fill=True)
pdf.cell(0, 6, "Keterangan", border=1, fill=True, new_x="LMARGIN", new_y="NEXT")
baris_identitas("Nama dan NIM", "Annisa Afrida  -  124140121")
baris_identitas("Nilai A", "digit terakhir NIM; kalau 0, pakai A = 5.   A = 1")
baris_identitas("Nilai B", "digit kedua dari belakang; kalau 0, pakai B = 3.   B = 2")
pdf.set_font("Helvetica", "B", 9.5)
pdf.cell(38, 6, "Sub-CPMK", border=1)
pdf.set_font("Helvetica", "", 9.5)
pdf.multi_cell(0, 6, "12.1 Menerapkan SQL untuk membuat, mengisi, dan menghubungkan tabel di PostgreSQL; 12.2 Menerapkan SQLAlchemy dan Alembic untuk menyambungkan FastAPI ke PostgreSQL", border=1)
pdf.set_x(10)
pdf.set_font("Helvetica", "B", 9.5)
pdf.cell(38, 6, "Alat", border=1)
pdf.set_font("Helvetica", "", 9.5)
pdf.multi_cell(0, 6, "PostgreSQL, psql atau DBeaver, Python venv dengan FastAPI, SQLAlchemy, psycopg, dan Alembic", border=1)
pdf.ln(2)

# ---- Kotak Aturan ----
pdf.set_fill_color(*EMAS)
pdf.set_font("Helvetica", "B", 9.5)
pdf.cell(0, 6, "Aturan", fill=True, new_x="LMARGIN", new_y="NEXT")
pdf.set_fill_color(*TAN)
pdf.set_font("Helvetica", "", 9.5)
pdf.multi_cell(0, 5.5, "Kerjakan berurutan dari tingkat 1. Setiap jawaban disertai bukti: tangkapan layar atau kode, dan satu kalimat alasan. Diskusi boleh, tetapi kode dan tulisan milik sendiri. Kalau macet lebih dari tiga menit, buka lagi slide atau modul, bukan kunci.", fill=True)
pdf.ln(2)
pdf.paragraf(
    "Repositori latihan: " + REPO + " - satu commit per soal, daftar commit ada di akhir lembar ini. "
    "Password basis data hanya ada di berkas .env dan tidak pernah di-commit."
)

# ================= Tingkat 1 =================
pdf.tingkat("Tingkat 1, Dasar (10 menit)")
pdf.subcpmk("SUB-CPMK 12.1")
pdf.soal("Soal 1.1 Data diri",
         "Tambahkan diri kalian ke tabel mahasiswa dengan NIM sendiri, lalu ambil 3 + (A mod 3) mata kuliah lewat INSERT ke krs semester 3.")
pdf.jawaban_label()
pdf.paragraf(
    "Basis data krs_124140121 dibuat di PostgreSQL 16 (pengguna annisa), lalu schema.sql dan seed.sql dijalankan: "
    "3 tabel (mahasiswa, matkul, krs), 3 mahasiswa, 5 mata kuliah, 6 baris KRS."
)
pdf.kode(
    "INSERT INTO mahasiswa (nim, nama) VALUES ('124140121', 'Annisa Afrida');\n"
    "INSERT INTO krs (mahasiswa_id, matkul_id, semester)\n"
    "SELECT m.id, k.id, 3 FROM mahasiswa m, matkul k\n"
    "WHERE m.nim = '124140121'\n"
    "  AND k.kode IN ('IF25-22014', 'IF25-22017', 'IF25-21012');"
)
pdf.paragraf(
    "Hasil: Annisa Afrida (id 4) mengambil Pengembangan Aplikasi Web, Pengembangan Aplikasi Mobile, dan Basis Data, "
    "masing-masing 3 SKS. Catatan: rumus lembar 3 + (A mod 3) = 4, sedangkan soal di portal meminta tiga mata kuliah, "
    "jadi saya ambil tiga. (Tugas Bagian 1 No 1-2.)"
)
pdf.alasan("Data diri harus tercatat sebagai mahasiswa agar KRS-nya bisa dihubungkan lewat JOIN, bukan ditulis lepas.")

pdf.soal("Soal 1.2 Tanya data",
         "Tampilkan mata kuliah ber-SKS 3 urut nama, lalu ubah SKS satu mata kuliah pilihan dengan UPDATE ... WHERE. Tunjukkan SELECT sebelum dan sesudah.")
pdf.jawaban_label()
pdf.kode(
    "SELECT kode, nama, sks FROM matkul WHERE sks = 3 ORDER BY nama;\n"
    "-- Basis Data, Jaringan Komputer, Pengembangan Aplikasi Mobile,\n"
    "-- Pengembangan Aplikasi Web (4 baris)\n\n"
    "UPDATE matkul SET sks = 2 WHERE kode = 'IF25-21020';\n"
    "-- sebelum: Jaringan Komputer 3 SKS; sesudah: Jaringan Komputer 2 SKS\n"
    "-- (nilai dikembalikan ke 3 agar data seed utuh untuk Tingkat 2-3)"
)
pdf.alasan("UPDATE selalu memakai WHERE berdasarkan kode, karena tanpa WHERE semua baris ikut berubah.")
pdf.periksa()

# ================= Tingkat 2 =================
pdf.tingkat("Tingkat 2, Menengah (15 menit)")
pdf.subcpmk("SUB-CPMK 12.1")
pdf.soal("Soal 2.1 KRS lengkap",
         "Tampilkan nama mahasiswa, nama mata kuliah, dan SKS untuk semester 3 dengan JOIN tiga tabel.")
pdf.jawaban_label()
pdf.kode(
    "SELECT m.nama AS mahasiswa, k.nama AS matkul, k.sks\n"
    "FROM krs r\n"
    "JOIN mahasiswa m ON m.id = r.mahasiswa_id\n"
    "JOIN matkul k ON k.id = r.matkul_id\n"
    "WHERE r.semester = 3 ORDER BY m.nama, k.nama;"
)
pdf.paragraf("Hasil: 9 baris - Annisa 3, Rani 3, Bima 2, Sari 1 mata kuliah. (Tugas Bagian 1 No 3.)")
pdf.alasan("JOIN menghubungkan lewat id, jadi nama tidak perlu disalin ke tiap tabel.")
pdf.soal("Soal 2.2 Rekap",
         "Hitung total SKS setiap mahasiswa, lalu tampilkan hanya yang totalnya di atas 6 + B.")
pdf.jawaban_label()
pdf.kode(
    "SELECT m.nama AS mahasiswa, SUM(k.sks) AS total_sks\n"
    "FROM krs r JOIN mahasiswa m ON m.id = r.mahasiswa_id\n"
    "JOIN matkul k ON k.id = r.matkul_id\n"
    "WHERE r.semester = 3 GROUP BY m.nama\n"
    "HAVING SUM(k.sks) > 6 + 2 ORDER BY total_sks DESC, m.nama;"
)
pdf.paragraf(
    "Hasil: Annisa Afrida 9 SKS, Rani 9 SKS. Bima (6) dan Sari (3) tidak tampil. "
    "Hasilnya sama bila batas ditulis > 6 seperti soal di portal. (Tugas Bagian 1 No 4.)"
)
pdf.alasan("HAVING menyaring sesudah agregasi, sedangkan WHERE tidak bisa dipakai untuk hasil SUM.")
pdf.periksa()

# ================= Tingkat 3 =================
pdf.tingkat("Tingkat 3, Tantangan (10 menit)")
pdf.subcpmk("SUB-CPMK 12.2")
pdf.soal("Soal 3.1 Sambung API",
         "Kerjakan TODO di app/: model Matkul, dependency get_db, lalu GET /matkul dan POST /matkul memakai basis data. Kode duplikat dibalas 409.")
pdf.jawaban_label()
pdf.paragraf(
    "database.py: engine dari DATABASE_URL di .env, class Base(DeclarativeBase), dan get_db() yang membuka Session(engine), "
    "yield, lalu menutupnya. models.py: class Matkul(Base) dengan id, kode VARCHAR(12) UNIQUE, nama TEXT, sks INT CHECK 1-6. "
    "app/main.py: GET /matkul (filter sks, batas bawaan 6 = 5 + A), GET /matkul/{kode} 404 bila tidak ada, POST /matkul 201 dan "
    "409 bila kode sudah ada, plus PUT dan DELETE dengan 404 bila kode tidak ditemukan. Semua memakai Depends(get_db)."
)
pdf.kode(
    "# coba.py: tambah satu mata kuliah, jalankan dua kali\n"
    "# Jalankan 1: Ditambahkan: IF25-21040 - Rekayasa Perangkat Lunak (3 SKS)\n"
    "# Jalankan 2: Sudah ada (tidak diduplikasi); psql: 1 baris IF25-21040\n\n"
    "# coba_tanpa_commit.py: db.commit() dihapus, tambah IF25-21030\n"
    "# Di dalam sesi baris terlihat; setelah sesi ditutup psql: 0 baris"
)
pdf.paragraf(
    "Uji API (16 pemeriksaan curl): GET /matkul 6 baris, POST 201 lalu 409 saat duplikat, 422 untuk sks=tiga dan SKS 9, "
    "PUT 200 dan 404, DELETE 204 dan 404, CORS untuk Origin http://localhost:3000. (Tugas Bagian 2 No 1-4, Bagian 3 No 3.)"
)
pdf.alasan("db.add() hanya menyimpan sementara di sesi; data baru benar-benar tersimpan setelah db.commit() dipanggil.")
pdf.soal("Soal 3.2 Bukti permanen",
         "Tambah satu mata kuliah lewat /docs, matikan server, nyalakan lagi, lalu tunjukkan data masih ada. Halaman Next.js P11 harus tetap berjalan tanpa diubah.")
pdf.jawaban_label()
pdf.paragraf(
    "POST /matkul IF25-21030 Kecerdasan Buatan lewat API (seperti Execute di /docs): HTTP 201, dan psql menunjukkan 1 baris. "
    "Server dimatikan (curl: connection refused), lalu dinyalakan lagi. GET /matkul setelah restart tetap menampilkan IF25-21030 (id 9), "
    "dan psql tetap menunjukkan 1 baris. Halaman Next.js P11 tidak diubah karena bentuk respons GET /matkul sama seperti sebelumnya. "
    "(Tugas Bagian 3 No 4.)"
)
pdf.alasan("Di P11 data seperti ini hilang saat server mati karena hanya ada di list Python; di P12 ia tinggal di PostgreSQL.")
pdf.subjudul("Tangkapan /docs API KRS")
pdf.gambar("docs-krs.png")
pdf.periksa()

# ================= Pengayaan =================
pdf.tingkat("Pengayaan (sisa)")
pdf.subcpmk("SUB-CPMK 12.2")
pdf.soal("Soal 4 Migrasi",
         "Inisialisasi Alembic, tambahkan kolom deskripsi ke model Matkul, buat migrasi autogenerate, baca berkasnya, lalu upgrade head. Tempel isi berkas migrasi.")
pdf.jawaban_label()
pdf.paragraf(
    "alembic init alembic; env.py diarahkan ke Base.metadata dan DATABASE_URL dari .env. Migrasi pertama a448117702ce 'buat tabel matkul' "
    "dibuat dengan autogenerate, dibaca, lalu disesuaikan (perintah drop_table mahasiswa/krs hasil autogenerate saya hapus, karena kedua tabel itu "
    "dibuat lewat schema.sql) dan ditandai selesai dengan alembic stamp head karena tabel sudah ada. alembic check: No new upgrade operations detected."
)
pdf.kode(
    "# app/alembic/versions/affd94cb4e5e_tambah_kolom_deskripsi_ke_matkul.py\n"
    "def upgrade():\n"
    "    op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))\n\n"
    "def downgrade():\n"
    "    op.drop_column('matkul', 'deskripsi')"
)
pdf.paragraf(
    "Setelah alembic upgrade head, head menjadi affd94cb4e5e dan psql \\d matkul menunjukkan kolom deskripsi (text, boleh kosong). "
    "(Tugas Bagian 3 No 1-2.)"
)
pdf.alasan("Migrasi mencatat perubahan skema sebagai berkas, jadi skema bisa dibuat ulang dan ditelusuri, bukan hanya diingat.")

# ---- Setelah selesai ----
pdf.set_font("Helvetica", "B", 11)
pdf.cell(0, 7, "Setelah selesai", new_x="LMARGIN", new_y="NEXT")
pdf.paragraf(
    "Soal yang paling sulit: Soal 4 (Migrasi) - autogenerate Alembic sempat mengira tabel mahasiswa dan krs harus dihapus "
    "karena keduanya tidak ada di metadata SQLAlchemy, jadi berkas migrasinya harus dibaca dan disesuaikan dengan tangan."
)

# ================= Lampiran Tugas =================
pdf.tingkat("Lampiran Tugas Praktikum Minggu 12 - Bagian 4")
pdf.subjudul("4.1 Rancang tabel kategori dan item sesuai tema UTS")
pdf.paragraf(
    "Tema UTS: Resep Masakan Nusantara (12 resep dari koleksi.json). Kategori yang tadinya teks bebas di tiap resep dijadikan tabel sendiri "
    "supaya konsisten. Tabel kategori: id SERIAL PK, nama VARCHAR(50) UNIQUE NOT NULL, deskripsi TEXT. Tabel item: id SERIAL PK, "
    "judul VARCHAR(100) UNIQUE NOT NULL, kategori_id INT REFERENCES kategori(id) ON DELETE RESTRICT, daerah_asal VARCHAR(100) NOT NULL, "
    "waktu_masak INT CHECK > 0, tingkat_kesulitan CHECK IN ('mudah','sedang','sulit'). Satu kategori punya banyak resep; satu resep punya "
    "tepat satu kategori. Isi awal: 4 kategori (Makanan Utama, Kudapan, Sambal, Minuman). (Tugas Bagian 4 No 1.)"
)
pdf.subjudul("Diagram tabel")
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

pdf.subjudul("4.2 Bangun API FastAPI dengan SQLAlchemy dan migrasi Alembic")
pdf.paragraf(
    "uts-api/: model Kategori dan Item, seed_resep.py (4 kategori, 12 resep, boleh dijalankan dua kali), migrasi Alembic b27a18a7a369 "
    "'buat tabel kategori dan item' dengan tabel versi sendiri (alembic_version_resep) supaya tidak bentrok dengan Alembic API KRS. Endpoint: "
    "GET/POST /kategori, GET/POST/PUT/DELETE /item. Uji: GET /item menampilkan 12 resep; POST Gudeg 201 lalu 409 saat duplikat; 422 untuk "
    "tingkat_kesulitan 'gampang'; PUT/DELETE 404 untuk id 999; setelah hapus, kembali 12 item. (Tugas Bagian 4 No 2.)"
)
pdf.subjudul("Tangkapan /docs API Resep")
pdf.gambar("docs-resep.png")
pdf.subjudul("4.3 Website UTS memakai fetch ke API, tidak lagi localStorage")
pdf.paragraf(
    "uts-web/KoleksiProvider.jsx: useEffect fetch GET /item dan GET /kategori; tambah() POST /item; hapus() DELETE /item/{id}. Tambah.jsx: "
    "simpan() menunggu POST selesai dan menampilkan galat API (mis. 409) sebelum pindah halaman. Pemetaan nama: form 'Makanan' menjadi "
    "'Makanan Utama', 'tinggi' menjadi 'sulit'. Uji: npm run build berhasil; bundle hasil build mengandung alamat API dan tidak lagi "
    "mengandung kunci localStorage lama; vite preview di localhost:5173 membalas 200; CORS API mengizinkan Origin http://localhost:5173. "
    "(Tugas Bagian 4 No 3.)"
)
pdf.subjudul("Tangkapan website UTS (halaman koleksi, data dari API)")
pdf.gambar("web-uts.png")
pdf.subjudul("4.4 Dokumen ini")
pdf.paragraf(
    "Berkas ini (124140121_TUGAS3_PEMWEB.pdf) berisi tautan repo, diagram tabel, tangkapan /docs, dan bukti data setelah restart di atas. "
    "(Tugas Bagian 4 No 4.)"
)

# ---- Daftar commit ----
pdf.set_font("Helvetica", "B", 12)
pdf.set_fill_color(220, 230, 245)
pdf.cell(0, 8, "Daftar Commit (satu commit per soal)", fill=True, new_x="LMARGIN", new_y="NEXT")
pdf.ln(2)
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
