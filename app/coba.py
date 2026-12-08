"""Coba SQLAlchemy: cetak mata kuliah ber-SKS 3 urut nama.

Jalankan dari folder app/:  python coba.py
"""

from database import engine
from models import Matkul
from sqlalchemy.orm import Session

with Session(engine) as db:
    matkul = (
        db.query(Matkul)
        .filter(Matkul.sks == 3)
        .order_by(Matkul.nama)
        .all()
    )
    for m in matkul:
        print(f"{m.kode} - {m.nama} ({m.sks} SKS)")
