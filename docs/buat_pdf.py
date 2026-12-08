"""Bangun 124140121_TUGAS3_PEMWEB.pdf - Laporan Praktikum 12 Bagian 4 No 4.

Dibangun DARI AWAL memakai dua skill dari skills.rar:
- pdf-reading: inventaris Lembar Hands-on P12.pdf (LaTeX, font Poppins /
  Open Sans / JetBrains Mono, logo ITERA) + rasterisasi 150 DPI.
- ui-ux-pro-max: --design-system (Minimalism & Swiss Style, kontras 4.5:1,
  hierarki tipografi, tanpa emoji, spasi konsisten).

Font template (Poppins, Open Sans, JetBrains Mono) diunduh dari Google
Fonts dan disimpan di docs/fonts/; logo di docs/logo-itera*.png.
Jalankan dari folder prak-12-paw:  .venv/bin/python docs/buat_pdf.py
Butuh docs/docs-krs.png, docs/docs-resep.png, docs/web-uts.png.
"""
import os
from fpdf import FPDF

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
FONTS = os.path.join(DOCS, "fonts")
REPO = "https://github.com/ansaafrda/prak-12-paw"

# Palet: emas + hitam template, tinta slate (kontras >= 4.5:1, cek ui-ux).
EMAS = (198, 162, 39)
EMAS_GELAP = (163, 130, 24)
TAN = (245, 238, 221)
HITAM = (17, 17, 17)
MERAH = (198, 40, 40)
TINTA = (15, 23, 42)
ABU = (71, 85, 105)
GARIS = (228, 229, 231)
KODE_BG = (241, 245, 249)
HIJAU_HDR = (34, 120, 90)
BIRU_HDR = (30, 90, 140)

# Geometri template (diukur dari Lembar Hands-on P12.pdf, LaTeX):
# margin kiri/kanan 23 mm, lebar konten 164 mm.
ML = 23
CW = 164
XR = ML + CW  # 187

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
    def setup_fonts(self):
        self.add_font("Poppins", "", os.path.join(FONTS, "Poppins-400.ttf"))
        self.add_font("Poppins", "I", os.path.join(FONTS, "Poppins-400I.ttf"))
        self.add_font("Poppins", "B", os.path.join(FONTS, "Poppins-700.ttf"))
        self.add_font("OpenSans", "", os.path.join(FONTS, "OpenSans-400.ttf"))
        self.add_font("OpenSans", "I", os.path.join(FONTS, "OpenSans-400I.ttf"))
        self.add_font("OpenSans", "B", os.path.join(FONTS, "OpenSans-700.ttf"))
        self.add_font("JetBrainsMono", "", os.path.join(FONTS, "JetBrainsMono-400.ttf"))
        self.add_font("JetBrainsMono", "B", os.path.join(FONTS, "JetBrainsMono-700.ttf"))

    def header(self):
        if self.page_no() == 1:
            return  # halaman 1 memakai kop besar di bawah
        self.set_font("Poppins", "B", 9)
        self.set_text_color(*EMAS_GELAP)
        self.cell(0, 5, "Lembar Hands-on Pertemuan 12  ", new_x="END")
        self.set_font("OpenSans", "", 9)
        self.set_text_color(*TINTA)
        self.cell(0, 5, "Basis Data PostgreSQL", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(*EMAS)
        self.set_line_width(0.4)
        self.line(ML, self.get_y(), XR, self.get_y())
        self.set_line_width(0.2)
        self.ln(4)

    def footer(self):
        self.set_y(-14)
        self.set_fill_color(*EMAS)
        self.rect(ML, self.get_y(), CW, 7, style="F")
        self.set_xy(ML, self.get_y() + 1)
        self.set_font("Poppins", "", 7.5)
        self.set_text_color(*TINTA)
        self.cell(124, 5, "Pengembangan Aplikasi Web, Teknik Informatika ITERA")
        self.cell(40, 5, f"Halaman {self.page_no()}", align="R")

    # ---------- elemen template ----------
    def garis_dua(self, x=ML, y=None):
        y = y if y is not None else self.get_y()
        self.set_fill_color(*EMAS)
        self.rect(x, y, 22, 1.8, style="F")
        self.set_fill_color(*MERAH)
        self.rect(x + 23, y, 9, 1.8, style="F")
        self.set_y(y + 4)

    def tingkat(self, teks):
        self.ln(4)
        self.set_font("Poppins", "B", 17)
        self.set_text_color(63, 58, 20)
        self.cell(0, 9, teks, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(*TINTA)
        self.garis_dua()
        self.ln(2)

    def subcpmk(self, teks):
        self.set_font("Poppins", "B", 8.5)
        self.set_text_color(*EMAS_GELAP)
        self.cell(0, 5, teks, new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(*TINTA)
        self.ln(1)

    def soal(self, judul, pertanyaan):
        # Jaga kotak soal tetap utuh di satu halaman (Swiss: tanpa elemen terpotong).
        self.set_font("OpenSans", "", 10)
        n_baris = max(1, len(self.multi_cell(0, 5.5, pertanyaan, dry_run=True, output="LINES")))
        tinggi = 8 + n_baris * 5.5 + 5
        if self.get_y() + tinggi > 282 - 18:
            self.add_page()
        y0 = self.get_y()
        self.set_draw_color(200, 200, 200)
        self.rect(ML, y0, CW, tinggi)
        self.set_fill_color(*TAN)
        self.rect(ML, y0, CW, 8, style="F")
        self.set_xy(ML + 4, y0 + 1)
        self.set_font("Poppins", "B", 10.5)
        self.cell(0, 6, judul, new_x="LMARGIN", new_y="NEXT")
        self.set_xy(ML + 4, y0 + 10)
        self.set_font("OpenSans", "", 10)
        self.multi_cell(CW - 8, 5.5, pertanyaan)
        self.set_y(y0 + tinggi + 3)

    def jawaban_label(self):
        self.set_font("Poppins", "B", 10)
        self.cell(0, 6, "Jawaban", new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def paragraf(self, teks):
        self.set_font("OpenSans", "", 10)
        self.multi_cell(0, 5.6, teks)
        self.ln(2)

    def alasan(self, teks):
        self.set_font("OpenSans", "I", 10)
        self.set_text_color(*ABU)
        self.multi_cell(0, 5.6, "Alasan: " + teks)
        self.set_text_color(*TINTA)
        self.ln(3)

    def kode(self, teks):
        self.set_font("JetBrainsMono", "", 8.5)
        lines = teks.split("\n")
        h = len(lines) * 4.6 + 4
        if self.get_y() + h > 282 - 18:
            self.add_page()
        y0 = self.get_y()
        self.set_fill_color(*KODE_BG)
        self.rect(ML, y0, CW, h, style="F")
        self.set_fill_color(*EMAS)
        self.rect(ML, y0, 1.5, h, style="F")
        self.set_xy(ML + 4, y0 + 2)
        self.multi_cell(CW - 8, 4.6, teks)
        self.set_y(y0 + h + 3)

    def gambar(self, nama, keterangan, lebar=150):
        path = os.path.join(DOCS, nama)
        if self.get_y() + 140 > 282 - 18:
            self.add_page()
        if os.path.exists(path):
            self.image(path, x=ML + (CW - lebar) / 2, w=lebar)
            self.ln(2)
            self.set_font("OpenSans", "I", 8.5)
            self.set_text_color(*ABU)
            self.cell(0, 5, keterangan, align="C", new_x="LMARGIN", new_y="NEXT")
            self.set_text_color(*TINTA)
            self.ln(3)
        else:
            self.set_font("OpenSans", "I", 9)
            self.cell(0, 6, f"(tangkapan layar belum tersedia: {nama})", new_x="LMARGIN", new_y="NEXT")
            self.ln(2)

    def periksa(self):
        self.set_font("Poppins", "B", 10)
        self.cell(0, 6, "Periksa berpasangan sebelum lanjut", new_x="LMARGIN", new_y="NEXT")
        self.set_font("OpenSans", "", 10)
        self.multi_cell(0, 5.6, "Diperiksa sendiri dengan uji psql dan curl; bukti tiap soal ada di docs/ repo. "
                        "Tidak ada teman sebangku saat pengerjaan ini.")
        self.ln(2)

    def subjudul(self, teks):
        self.set_font("Poppins", "B", 11.5)
        self.cell(0, 7, teks, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)


pdf = PDF()
pdf.setup_fonts()
pdf.alias_nb_pages()
pdf.set_auto_page_break(auto=True, margin=18)
pdf.set_margins(ML, 12, ML)
pdf.add_page()

# ================= Halaman 1: kop + blok judul + identitas =================
# Kepala kecil seperti template (teks emas + garis), lalu kop prodi.
pdf.set_y(8)
pdf.set_font("Poppins", "B", 9)
pdf.set_text_color(*EMAS_GELAP)
pdf.cell(0, 5, "Lembar Hands-on Pertemuan 12  ", new_x="END")
pdf.set_font("OpenSans", "", 9)
pdf.set_text_color(*TINTA)
pdf.cell(0, 5, "Basis Data PostgreSQL", new_x="LMARGIN", new_y="NEXT")
pdf.set_draw_color(*EMAS)
pdf.set_line_width(0.4)
pdf.line(ML, pdf.get_y(), XR, pdf.get_y())
pdf.set_line_width(0.2)

y_kop = 14
pdf.image(os.path.join(DOCS, "logo-itera.png"), x=ML, y=y_kop, w=20)
pdf.image(os.path.join(DOCS, "logo-diktisaintek.png"), x=164, y=13, w=23)
pdf.set_xy(48, y_kop + 5)
pdf.set_font("Poppins", "B", 12)
pdf.cell(114, 6, "Program Studi Teknik Informatika", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(48)
pdf.set_font("OpenSans", "", 10)
pdf.cell(114, 6, "Institut Teknologi Sumatera", align="C", new_x="LMARGIN", new_y="NEXT")

# Blok judul hitam (template: atas 44 mm, tinggi 57 mm)
x0, y0 = ML, 44
h_blok = 57
pdf.set_fill_color(*HITAM)
pdf.rect(x0, y0, CW, h_blok, style="F")
pdf.set_fill_color(*MERAH)
pdf.rect(x0, y0, 3, h_blok, style="F")
tx = x0 + 8
pdf.set_xy(tx, y0 + 5)
pdf.set_font("Poppins", "B", 8.5)
pdf.set_text_color(*EMAS)
pdf.cell(0, 5, "IF25-22014 PENGEMBANGAN APLIKASI WEB", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(tx)
pdf.set_font("Poppins", "", 15)
pdf.set_text_color(*EMAS)
pdf.cell(0, 8, "Lembar Hands-on Pertemuan 12", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(tx)
pdf.set_font("Poppins", "B", 26)
pdf.set_text_color(255, 255, 255)
pdf.cell(0, 13, "Basis Data PostgreSQL", new_x="LMARGIN", new_y="NEXT")
pdf.garis_dua(x=tx, y=pdf.get_y() + 1)
pdf.set_x(tx)
pdf.set_font("OpenSans", "", 9.5)
pdf.set_text_color(*EMAS)
pdf.cell(0, 5, "Hands-on bertingkat untuk fase Hands-on (35 menit). Berkas awal: starter/.", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(tx)
pdf.set_font("Poppins", "B", 10)
pdf.set_text_color(255, 255, 255)
pdf.cell(0, 5, "Tim Pengajar", new_x="LMARGIN", new_y="NEXT")
pdf.set_x(tx)
pdf.set_font("OpenSans", "", 8.5)
pdf.set_text_color(210, 210, 210)
pdf.cell(0, 5, "Pengembangan Aplikasi Web. Tahun 2026", new_x="LMARGIN", new_y="NEXT")
pdf.set_text_color(*TINTA)
pdf.set_y(y0 + h_blok + 5)

# ---- Tabel identitas (template: header emas, garis baris, tanpa garis vertikal) ----
def baris_id(kunci, nilai, tebal_nilai=False):
    y = pdf.get_y()
    pdf.set_font("OpenSans", "B", 9.5)
    pdf.set_xy(ML + 2, y)
    pdf.cell(42, 6, kunci)
    pdf.set_font("OpenSans", "B" if tebal_nilai else "", 9.5)
    pdf.set_xy(ML + 47, y)
    pdf.multi_cell(CW - 47, 6, nilai)
    y1 = pdf.get_y()
    pdf.set_draw_color(*GARIS)
    pdf.line(ML, y1, XR, y1)
    pdf.set_y(y1 + 1)

pdf.set_fill_color(*EMAS)
pdf.rect(ML, pdf.get_y(), CW, 7, style="F")
pdf.set_font("Poppins", "B", 10)
pdf.set_xy(ML + 2, pdf.get_y() + 1)
pdf.cell(42, 5, "Isi", align="C")
pdf.set_x(ML + 47)
pdf.cell(CW - 47, 5, "Keterangan", align="C")
pdf.set_y(pdf.get_y() + 8)
baris_id("Nama dan NIM", "Annisa Afrida  -  124140121", tebal_nilai=True)
baris_id("Nilai A", "digit terakhir NIM; kalau 0, pakai A = 5.        A = 1", tebal_nilai=True)
baris_id("Nilai B", "digit kedua dari belakang; kalau 0, pakai B = 3.        B = 2", tebal_nilai=True)
baris_id("Sub-CPMK", "12.1 Menerapkan SQL untuk membuat, mengisi, dan menghubungkan tabel di PostgreSQL; "
        "12.2 Menerapkan SQLAlchemy dan Alembic untuk menyambungkan FastAPI ke PostgreSQL")
baris_id("Alat", "PostgreSQL, psql atau DBeaver, Python venv dengan FastAPI, SQLAlchemy, psycopg, dan Alembic")
pdf.set_draw_color(*MERAH)
pdf.set_line_width(0.7)
pdf.line(ML, pdf.get_y(), XR, pdf.get_y())
pdf.set_line_width(0.2)
pdf.ln(3)

# ---- Kotak Aturan ----
pdf.set_fill_color(*EMAS)
pdf.rect(ML, pdf.get_y(), CW, 7, style="F")
pdf.set_xy(ML + 2, pdf.get_y() + 1)
pdf.set_font("Poppins", "B", 10)
pdf.cell(0, 5, "Aturan", new_x="LMARGIN", new_y="NEXT")
y0 = pdf.get_y()
pdf.set_font("OpenSans", "", 9.5)
pdf.set_xy(ML + 4, y0 + 2)
pdf.multi_cell(CW - 8, 5.5, "Kerjakan berurutan dari tingkat 1. Setiap jawaban disertai bukti: tangkapan layar atau kode, "
               "dan satu kalimat alasan. Diskusi boleh, tetapi kode dan tulisan milik sendiri. Kalau macet lebih dari "
               "tiga menit, buka lagi slide atau modul, bukan kunci.")
y1 = pdf.get_y() + 2
pdf.set_fill_color(*TAN)
pdf.rect(ML, y0, CW, y1 - y0, style="F")
pdf.set_fill_color(*EMAS)
pdf.rect(ML, y0, 1.5, y1 - y0, style="F")
pdf.set_xy(ML + 4, y0 + 2)
pdf.set_font("OpenSans", "", 9.5)
pdf.multi_cell(CW - 8, 5.5, "Kerjakan berurutan dari tingkat 1. Setiap jawaban disertai bukti: tangkapan layar atau kode, "
               "dan satu kalimat alasan. Diskusi boleh, tetapi kode dan tulisan milik sendiri. Kalau macet lebih dari "
               "tiga menit, buka lagi slide atau modul, bukan kunci.")
pdf.set_y(y1 + 3)

# ================= Tingkat 1 =================
pdf.tingkat("Tingkat 1, Dasar (10 menit)")
pdf.subcpmk("SUB-CPMK 12.1")
pdf.soal("Soal 1.1 Data diri",
         "Tambahkan diri kalian ke tabel mahasiswa dengan NIM sendiri, lalu ambil 3 + (A mod 3) mata kuliah lewat INSERT ke krs semester 3.")
pdf.jawaban_label()
pdf.paragraf("Basis data krs_124140121 dibuat di PostgreSQL 16 (pengguna annisa), lalu schema.sql dan seed.sql dijalankan: "
             "3 tabel (mahasiswa, matkul, krs), 3 mahasiswa, 5 mata kuliah, 6 baris KRS.")
pdf.kode("INSERT INTO mahasiswa (nim, nama) VALUES ('124140121', 'Annisa Afrida');\n"
         "INSERT INTO krs (mahasiswa_id, matkul_id, semester)\n"
         "SELECT m.id, k.id, 3 FROM mahasiswa m, matkul k\n"
         "WHERE m.nim = '124140121'\n"
         "  AND k.kode IN ('IF25-22014', 'IF25-22017', 'IF25-21012');")
pdf.paragraf("Hasil: Annisa Afrida (id 4) mengambil Pengembangan Aplikasi Web, Pengembangan Aplikasi Mobile, dan Basis Data, "
             "masing-masing 3 SKS. Catatan: rumus lembar 3 + (A mod 3) = 4, sedangkan soal di portal meminta tiga mata kuliah, "
             "jadi saya ambil tiga. (Tugas Bagian 1 No 1-2.)")
pdf.alasan("Data diri harus tercatat sebagai mahasiswa agar KRS-nya bisa dihubungkan lewat JOIN, bukan ditulis lepas.")

pdf.soal("Soal 1.2 Tanya data",
         "Tampilkan mata kuliah ber-SKS 3 urut nama, lalu ubah SKS satu mata kuliah pilihan dengan UPDATE ... WHERE. Tunjukkan SELECT sebelum dan sesudah.")
pdf.jawaban_label()
pdf.kode("SELECT kode, nama, sks FROM matkul WHERE sks = 3 ORDER BY nama;\n"
         "-- Basis Data, Jaringan Komputer, Pengembangan Aplikasi Mobile,\n"
         "-- Pengembangan Aplikasi Web (4 baris)\n\n"
         "UPDATE matkul SET sks = 2 WHERE kode = 'IF25-21020';\n"
         "-- sebelum: Jaringan Komputer 3 SKS; sesudah: Jaringan Komputer 2 SKS\n"
         "-- (nilai dikembalikan ke 3 agar data seed utuh untuk Tingkat 2-3)")
pdf.alasan("UPDATE selalu memakai WHERE berdasarkan kode, karena tanpa WHERE semua baris ikut berubah.")
pdf.periksa()

# ================= Tingkat 2 =================
pdf.tingkat("Tingkat 2, Menengah (15 menit)")
pdf.subcpmk("SUB-CPMK 12.1")
pdf.soal("Soal 2.1 KRS lengkap",
         "Tampilkan nama mahasiswa, nama mata kuliah, dan SKS untuk semester 3 dengan JOIN tiga tabel.")
pdf.jawaban_label()
pdf.kode("SELECT m.nama AS mahasiswa, k.nama AS matkul, k.sks\n"
         "FROM krs r\n"
         "JOIN mahasiswa m ON m.id = r.mahasiswa_id\n"
         "JOIN matkul k ON k.id = r.matkul_id\n"
         "WHERE r.semester = 3 ORDER BY m.nama, k.nama;")
pdf.paragraf("Hasil: 9 baris - Annisa 3, Rani 3, Bima 2, Sari 1 mata kuliah. (Tugas Bagian 1 No 3.)")
pdf.alasan("JOIN menghubungkan lewat id, jadi nama tidak perlu disalin ke tiap tabel.")
pdf.soal("Soal 2.2 Rekap",
         "Hitung total SKS setiap mahasiswa, lalu tampilkan hanya yang totalnya di atas 6 + B.")
pdf.jawaban_label()
pdf.kode("SELECT m.nama AS mahasiswa, SUM(k.sks) AS total_sks\n"
         "FROM krs r JOIN mahasiswa m ON m.id = r.mahasiswa_id\n"
         "JOIN matkul k ON k.id = r.matkul_id\n"
         "WHERE r.semester = 3 GROUP BY m.nama\n"
         "HAVING SUM(k.sks) > 6 + 2 ORDER BY total_sks DESC, m.nama;")
pdf.paragraf("Hasil: Annisa Afrida 9 SKS, Rani 9 SKS. Bima (6) dan Sari (3) tidak tampil. "
             "Hasilnya sama bila batas ditulis > 6 seperti soal di portal. (Tugas Bagian 1 No 4.)")
pdf.alasan("HAVING menyaring sesudah agregasi, sedangkan WHERE tidak bisa dipakai untuk hasil SUM.")
pdf.periksa()

# ================= Tingkat 3 =================
pdf.tingkat("Tingkat 3, Tantangan (10 menit)")
pdf.subcpmk("SUB-CPMK 12.2")
pdf.soal("Soal 3.1 Sambung API",
         "Kerjakan TODO di app/: model Matkul, dependency get_db, lalu GET /matkul dan POST /matkul memakai basis data. Kode duplikat dibalas 409.")
pdf.jawaban_label()
pdf.paragraf("database.py: engine dari DATABASE_URL di .env, class Base(DeclarativeBase), dan get_db() yang membuka Session(engine), "
             "yield, lalu menutupnya. models.py: class Matkul(Base) dengan id, kode VARCHAR(12) UNIQUE, nama TEXT, sks INT CHECK 1-6. "
             "app/main.py: GET /matkul (filter sks, batas bawaan 6 = 5 + A), GET /matkul/{kode} 404 bila tidak ada, POST /matkul 201 dan "
             "409 bila kode sudah ada, plus PUT dan DELETE dengan 404 bila kode tidak ditemukan. Semua memakai Depends(get_db).")
pdf.kode("# coba.py: tambah satu mata kuliah, jalankan dua kali\n"
         "# Jalankan 1: Ditambahkan: IF25-21040 - Rekayasa Perangkat Lunak (3 SKS)\n"
         "# Jalankan 2: Sudah ada (tidak diduplikasi); psql: 1 baris IF25-21040\n\n"
         "# coba_tanpa_commit.py: db.commit() dihapus, tambah IF25-21030\n"
         "# Di dalam sesi baris terlihat; setelah sesi ditutup psql: 0 baris")
pdf.paragraf("Uji API (16 pemeriksaan curl): GET /matkul 6 baris, POST 201 lalu 409 saat duplikat, 422 untuk sks=tiga dan SKS 9, "
             "PUT 200 dan 404, DELETE 204 dan 404, CORS untuk Origin http://localhost:3000. (Tugas Bagian 2 No 1-4, Bagian 3 No 3.)")
pdf.alasan("db.add() hanya menyimpan sementara di sesi; data baru benar-benar tersimpan setelah db.commit() dipanggil.")
pdf.soal("Soal 3.2 Bukti permanen",
         "Tambah satu mata kuliah lewat /docs, matikan server, nyalakan lagi, lalu tunjukkan data masih ada. Halaman Next.js P11 harus tetap berjalan tanpa diubah.")
pdf.jawaban_label()
pdf.paragraf("POST /matkul IF25-21030 Kecerdasan Buatan lewat API (seperti Execute di /docs): HTTP 201, dan psql menunjukkan 1 baris. "
             "Server dimatikan (curl: connection refused), lalu dinyalakan lagi. GET /matkul setelah restart tetap menampilkan IF25-21030 (id 9), "
             "dan psql tetap menunjukkan 1 baris. Halaman Next.js P11 tidak diubah karena bentuk respons GET /matkul sama seperti sebelumnya. "
             "(Tugas Bagian 3 No 4.)")
pdf.alasan("Di P11 data seperti ini hilang saat server mati karena hanya ada di list Python; di P12 ia tinggal di PostgreSQL.")
pdf.gambar("docs-krs.png", "Gambar 1 - Tangkapan /docs API KRS (GET, POST, PUT, DELETE /matkul).")
pdf.periksa()

# ================= Pengayaan =================
pdf.tingkat("Pengayaan (sisa)")
pdf.subcpmk("SUB-CPMK 12.2")
pdf.soal("Soal 4 Migrasi",
         "Inisialisasi Alembic, tambahkan kolom deskripsi ke model Matkul, buat migrasi autogenerate, baca berkasnya, lalu upgrade head. Tempel isi berkas migrasi.")
pdf.jawaban_label()
pdf.paragraf("alembic init alembic; env.py diarahkan ke Base.metadata dan DATABASE_URL dari .env. Migrasi pertama a448117702ce 'buat tabel matkul' "
             "dibuat dengan autogenerate, dibaca, lalu disesuaikan (perintah drop_table mahasiswa/krs hasil autogenerate saya hapus, karena kedua tabel itu "
             "dibuat lewat schema.sql) dan ditandai selesai dengan alembic stamp head karena tabel sudah ada. alembic check: No new upgrade operations detected.")
pdf.kode("# app/alembic/versions/affd94cb4e5e_tambah_kolom_deskripsi_ke_matkul.py\n"
         "def upgrade():\n"
         "    op.add_column('matkul', sa.Column('deskripsi', sa.Text(), nullable=True))\n\n"
         "def downgrade():\n"
         "    op.drop_column('matkul', 'deskripsi')")
pdf.paragraf("Setelah alembic upgrade head, head menjadi affd94cb4e5e dan psql \\d matkul menunjukkan kolom deskripsi (text, boleh kosong). "
             "(Tugas Bagian 3 No 1-2.)")
pdf.alasan("Migrasi mencatat perubahan skema sebagai berkas, jadi skema bisa dibuat ulang dan ditelusuri, bukan hanya diingat.")

pdf.subjudul("Setelah selesai")
pdf.paragraf("Soal yang paling sulit: Soal 4 (Migrasi) - autogenerate Alembic sempat mengira tabel mahasiswa dan krs harus dihapus "
             "karena keduanya tidak ada di metadata SQLAlchemy, jadi berkas migrasinya harus dibaca dan disesuaikan dengan tangan.")

# ================= Lampiran Tugas =================
pdf.tingkat("Lampiran Tugas Praktikum Minggu 12 - Bagian 4")
pdf.subjudul("4.1 Rancang tabel kategori dan item sesuai tema UTS")
pdf.paragraf("Tema UTS: Resep Masakan Nusantara (12 resep dari koleksi.json). Kategori yang tadinya teks bebas di tiap resep dijadikan tabel sendiri "
             "supaya konsisten. Tabel kategori: id SERIAL PK, nama VARCHAR(50) UNIQUE NOT NULL, deskripsi TEXT. Tabel item: id SERIAL PK, "
             "judul VARCHAR(100) UNIQUE NOT NULL, kategori_id INT REFERENCES kategori(id) ON DELETE RESTRICT, daerah_asal VARCHAR(100) NOT NULL, "
             "waktu_masak INT CHECK > 0, tingkat_kesulitan CHECK IN ('mudah','sedang','sulit'). Satu kategori punya banyak resep; satu resep punya "
             "tepat satu kategori. Isi awal: 4 kategori (Makanan Utama, Kudapan, Sambal, Minuman). (Tugas Bagian 4 No 1.)")

# Diagram tabel: dua mini-tabel berdampingan
pdf.set_font("Poppins", "B", 10.5)
pdf.cell(0, 7, "Diagram tabel", new_x="LMARGIN", new_y="NEXT")
if pdf.get_y() > 225:
    pdf.add_page()
y0 = pdf.get_y() + 2
w, h = 79, 46
for x, judul, warna, baris in [
    (ML, "kategori", BIRU_HDR, ["id SERIAL PK", "nama VARCHAR(50) UNIQUE", "deskripsi TEXT"]),
    (ML + 85, "item", HIJAU_HDR, ["id SERIAL PK", "judul VARCHAR(100) UNIQUE", "kategori_id INT FK -> kategori.id",
                               "daerah_asal VARCHAR(100)", "waktu_masak INT > 0", "tingkat_kesulitan"]),
]:
    pdf.set_fill_color(*warna)
    pdf.rect(x, y0, w, 8, style="F")
    pdf.set_xy(x, y0 + 1)
    pdf.set_font("Poppins", "B", 10)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(w, 6, judul, align="C")
    pdf.set_text_color(*TINTA)
    pdf.set_draw_color(*GARIS)
    pdf.rect(x, y0, w, h)
    pdf.set_font("JetBrainsMono", "", 8.5)
    for i, t in enumerate(baris):
        yy = y0 + 10 + i * 5.5
        pdf.set_xy(x + 3, yy)
        pdf.cell(w - 6, 5, t)
        if i < len(baris) - 1:
            pdf.line(x + 3, yy + 5, x + w - 3, yy + 5)
pdf.set_y(y0 + h + 3)
pdf.set_font("OpenSans", "I", 9)
pdf.set_text_color(*ABU)
pdf.cell(0, 5, "Relasi: satu kategori (1) mempunyai banyak item (n).", align="C", new_x="LMARGIN", new_y="NEXT")
pdf.set_text_color(*TINTA)
pdf.ln(4)

pdf.subjudul("4.2 Bangun API FastAPI dengan SQLAlchemy dan migrasi Alembic")
pdf.paragraf("uts-api/: model Kategori dan Item, seed_resep.py (4 kategori, 12 resep, boleh dijalankan dua kali), migrasi Alembic b27a18a7a369 "
             "'buat tabel kategori dan item' dengan tabel versi sendiri (alembic_version_resep) supaya tidak bentrok dengan Alembic API KRS. Endpoint: "
             "GET/POST /kategori, GET/POST/PUT/DELETE /item. Uji: GET /item menampilkan 12 resep; POST Gudeg 201 lalu 409 saat duplikat; 422 untuk "
             "tingkat_kesulitan 'gampang'; PUT/DELETE 404 untuk id 999; setelah hapus, kembali 12 item. (Tugas Bagian 4 No 2.)")
pdf.gambar("docs-resep.png", "Gambar 2 - Tangkapan /docs API Resep Nusantara (kategori dan item).")
pdf.subjudul("4.3 Website UTS memakai fetch ke API, tidak lagi localStorage")
pdf.paragraf("uts-web/KoleksiProvider.jsx: useEffect fetch GET /item dan GET /kategori; tambah() POST /item; hapus() DELETE /item/{id}. Tambah.jsx: "
             "simpan() menunggu POST selesai dan menampilkan galat API (mis. 409) sebelum pindah halaman. Pemetaan nama: form 'Makanan' menjadi "
             "'Makanan Utama', 'tinggi' menjadi 'sulit'. Uji: npm run build berhasil; bundle hasil build mengandung alamat API dan tidak lagi "
             "mengandung kunci localStorage lama; vite preview di localhost:5173 membalas 200; CORS API mengizinkan Origin http://localhost:5173. "
             "(Tugas Bagian 4 No 3.)")
pdf.gambar("web-uts.png", "Gambar 3 - Tangkapan website UTS, halaman koleksi dengan 12 resep dari API.")
pdf.subjudul("4.4 Dokumen ini")
pdf.paragraf("Berkas ini (124140121_TUGAS3_PEMWEB.pdf) berisi tautan repo, diagram tabel, tangkapan /docs, dan bukti data setelah restart di atas. "
             "Repositori latihan: " + REPO + " - satu commit per soal, daftar commit ada di bawah ini. "
             "Password basis data hanya ada di berkas .env dan tidak pernah di-commit. (Tugas Bagian 4 No 4.)")

# ---- Daftar commit (tabel) ----
pdf.set_font("Poppins", "B", 12)
pdf.set_fill_color(220, 230, 245)
pdf.cell(0, 8, "Daftar Commit (satu commit per soal)", fill=True, new_x="LMARGIN", new_y="NEXT")
pdf.ln(2)
pdf.set_fill_color(*EMAS)
pdf.set_font("Poppins", "B", 9)
pdf.cell(16, 6, "Soal", fill=True)
pdf.cell(24, 6, "SHA", fill=True)
pdf.cell(0, 6, "Perubahan", fill=True, new_x="LMARGIN", new_y="NEXT")
for kunci, (sha, pesan) in COMMIT.items():
    pdf.set_font("Poppins", "B", 9)
    pdf.cell(16, 5.5, kunci)
    pdf.set_font("JetBrainsMono", "", 8.5)
    pdf.cell(24, 5.5, sha)
    pdf.set_font("OpenSans", "", 9)
    pdf.cell(0, 5.5, pesan, new_x="LMARGIN", new_y="NEXT")
    pdf.set_draw_color(*GARIS)
    pdf.line(ML, pdf.get_y(), XR, pdf.get_y())
pdf.ln(3)
pdf.set_font("OpenSans", "", 9)
pdf.multi_cell(0, 5.5, f"Tautan lengkap tiap commit: {REPO}/commit/<sha-lengkap>. "
               "SHA lengkap tiap commit tercantum di jawaban tugas di portal "
               "(https://kuliah.mhabibalgifari.web.id/sesi/58).")
pdf.ln(3)
pdf.paragraf("Kesimpulan: data KRS dan data resep UTS sekarang tinggal di PostgreSQL. "
             "API FastAPI menjadi satu-satunya pintu ke data, SQLAlchemy memetakan tabel "
             "menjadi class, Alembic mencatat setiap perubahan skema, dan website UTS "
             "menampilkan data yang sama di laptop mana pun karena dibaca dari server.")

out = os.path.join(ROOT, "124140121_TUGAS3_PEMWEB.pdf")
pdf.output(out)
print("disimpan:", out)
