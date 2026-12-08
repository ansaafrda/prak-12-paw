"""Bagian 2 No 4: coba.py yang SAMA, tetapi baris db.commit() dihapus.

Jalankan dari folder app/:  python coba_tanpa_commit.py
Lalu cek di psql: baris IF25-21030 TIDAK ada, karena db.add() hanya
menyimpan sementara di sesi; tanpa commit, PostgreSQL membuang
perubahan saat sesi ditutup (rollback).
"""

from database import engine
from models import Matkul
from sqlalchemy.orm import Session

with Session(engine) as db:
    if db.query(Matkul).filter(Matkul.kode == "IF25-21030").first() is None:
        db.add(Matkul(kode="IF25-21030", nama="Kecerdasan Buatan", sks=3))
        # db.commit()  <- dihapus untuk soal ini
        print("Ditambahkan (tanpa commit): IF25-21030 - Kecerdasan Buatan")
    print("Di dalam sesi ini, barisnya terlihat:")
    for m in db.query(Matkul).filter(Matkul.sks == 3).order_by(Matkul.nama):
        print(f"{m.kode} - {m.nama} ({m.sks} SKS)")
print("Sesi ditutup tanpa commit.")
