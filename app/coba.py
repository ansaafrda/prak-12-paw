"""Coba SQLAlchemy: cetak mata kuliah ber-SKS 3 urut nama.

Jalankan dari folder app/:  python coba.py
"""

from database import engine
from models import Matkul
from sqlalchemy.orm import Session

with Session(engine) as db:
    # Bagian 2 No 3: tambahkan satu mata kuliah. Dijalankan dua kali:
    # jalankan pertama menambah dan commit; jalankan kedua menemukannya
    # sudah ada (kode UNIQUE) sehingga tidak diduplikasi, dan data tetap
    # ada karena sudah tersimpan di PostgreSQL, bukan di list Python.
    if db.query(Matkul).filter(Matkul.kode == "IF25-21040").first() is None:
        db.add(Matkul(kode="IF25-21040", nama="Rekayasa Perangkat Lunak", sks=3))
        db.commit()
        print("Ditambahkan: IF25-21040 - Rekayasa Perangkat Lunak (3 SKS)")
    else:
        print("Sudah ada: IF25-21040 - Rekayasa Perangkat Lunak (tidak diduplikasi)")

    matkul = (
        db.query(Matkul)
        .filter(Matkul.sks == 3)
        .order_by(Matkul.nama)
        .all()
    )
    for m in matkul:
        print(f"{m.kode} - {m.nama} ({m.sks} SKS)")
