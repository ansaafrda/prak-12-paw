"""Isi tabel kategori dan item dari data UTS (koleksi.json di repo uts-paw).

Jalankan dari folder uts-api/:  python seed_resep.py
Boleh dijalankan dua kali: data yang sudah ada dilewati (cek berdasarkan
nama kategori dan judul resep).
"""

from database import engine
from models import Item, Kategori
from sqlalchemy.orm import Session

KATEGORI = ["Makanan Utama", "Kudapan", "Sambal", "Minuman"]

RESEP = [
    ("Seblak", "Kudapan", "Bandung, Jawa Barat", 25, "mudah"),
    ("Papeda", "Makanan Utama", "Papua dan Maluku", 20, "sedang"),
    ("Seruit", "Sambal", "Lampung", 45, "sedang"),
    ("Rawon", "Makanan Utama", "Jawa Timur", 120, "sedang"),
    ("Sagu Lempeng", "Kudapan", "Maluku", 30, "sedang"),
    ("Ayam Woku", "Makanan Utama", "Manado, Sulawesi Utara", 60, "sedang"),
    ("Kopi Dabe", "Minuman", "Tidore, Maluku Utara", 15, "mudah"),
    ("Jus Martabe", "Minuman", "Medan, Sumatera Utara", 10, "mudah"),
    ("Bika Ambon", "Kudapan", "Medan, Sumatera Utara", 120, "sulit"),
    ("Pempek", "Kudapan", "Palembang, Sumatera Selatan", 75, "sedang"),
    ("Burgo", "Makanan Utama", "Palembang, Sumatera Selatan", 45, "sedang"),
    ("Sambal Terasi", "Sambal", "Nusantara (khas Jawa)", 15, "mudah"),
]

with Session(engine) as db:
    for nama in KATEGORI:
        if db.query(Kategori).filter(Kategori.nama == nama).first() is None:
            db.add(Kategori(nama=nama))
    db.commit()
    kat = {k.nama: k.id for k in db.query(Kategori).all()}
    for judul, kategori, daerah, waktu, tingkat in RESEP:
        if db.query(Item).filter(Item.judul == judul).first() is None:
            db.add(Item(
                judul=judul, kategori_id=kat[kategori], daerah_asal=daerah,
                waktu_masak=waktu, tingkat_kesulitan=tingkat,
            ))
    db.commit()
    print(f"Kategori: {db.query(Kategori).count()}, Item: {db.query(Item).count()}")
