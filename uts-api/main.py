"""API Resep Nusantara — Praktikum 12 Bagian 4 (studi kasus website UTS).

Annisa Afrida — NIM 124140121. Tema UTS: Resep Masakan Nusantara.
Tabel kategori dan item di basis data krs_124140121 (PostgreSQL),
diakses lewat SQLAlchemy + migrasi Alembic.

Jalankan dari folder uts-api/:
    fastapi dev main.py --port 8001
Lalu buka http://127.0.0.1:8001/docs
"""

from typing import Literal

from fastapi import Depends, FastAPI, HTTPException, Query, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from models import Item, Kategori

app = FastAPI(title="API Resep Nusantara")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class KategoriIn(BaseModel):
    nama: str = Field(min_length=3, examples=["Kudapan"])
    deskripsi: str | None = None


class KategoriOut(KategoriIn):
    id: int


class ItemIn(BaseModel):
    judul: str = Field(min_length=3, examples=["Seblak"])
    kategori_id: int = Field(examples=[2])
    daerah_asal: str = Field(min_length=3, examples=["Bandung, Jawa Barat"])
    waktu_masak: int = Field(ge=1, examples=[25])
    tingkat_kesulitan: Literal["mudah", "sedang", "sulit"] = "mudah"


class ItemOut(ItemIn):
    id: int
    kategori: str | None = None


def _ke_out(i: Item) -> ItemOut:
    return ItemOut(
        id=i.id, judul=i.judul, kategori_id=i.kategori_id,
        kategori=i.kategori.nama if i.kategori else None,
        daerah_asal=i.daerah_asal, waktu_masak=i.waktu_masak,
        tingkat_kesulitan=i.tingkat_kesulitan,
    )


@app.get("/")
def beranda():
    return {"pesan": "API Resep Nusantara berjalan"}


@app.get("/kategori", response_model=list[KategoriOut])
def daftar_kategori(db: Session = Depends(get_db)):
    return db.query(Kategori).order_by(Kategori.nama).all()


@app.post("/kategori", response_model=KategoriOut, status_code=201)
def tambah_kategori(kat: KategoriIn, db: Session = Depends(get_db)):
    if db.query(Kategori).filter(Kategori.nama == kat.nama).first() is not None:
        raise HTTPException(status_code=409, detail=f"Kategori {kat.nama} sudah ada")
    baru = Kategori(**kat.model_dump())
    db.add(baru)
    db.commit()
    db.refresh(baru)
    return baru


@app.get("/item", response_model=list[ItemOut])
def daftar_item(
    kategori_id: int | None = Query(default=None),
    batas: int = Query(default=12, ge=1),
    db: Session = Depends(get_db),
):
    query = db.query(Item).order_by(Item.judul)
    if kategori_id is not None:
        query = query.filter(Item.kategori_id == kategori_id)
    return [_ke_out(i) for i in query.limit(batas).all()]


@app.get("/item/{item_id}", response_model=ItemOut)
def detail_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item {item_id} tidak ditemukan")
    return _ke_out(item)


@app.post("/item", response_model=ItemOut, status_code=201)
def tambah_item(item: ItemIn, db: Session = Depends(get_db)):
    if db.query(Kategori).filter(Kategori.id == item.kategori_id).first() is None:
        raise HTTPException(
            status_code=404, detail=f"Kategori {item.kategori_id} tidak ditemukan"
        )
    if db.query(Item).filter(Item.judul == item.judul).first() is not None:
        raise HTTPException(status_code=409, detail=f"Resep {item.judul} sudah ada")
    baru = Item(**item.model_dump())
    db.add(baru)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail=f"Resep {item.judul} sudah ada")
    db.refresh(baru)
    return _ke_out(baru)


@app.put("/item/{item_id}", response_model=ItemOut)
def ubah_item(item_id: int, item: ItemIn, db: Session = Depends(get_db)):
    lama = db.query(Item).filter(Item.id == item_id).first()
    if lama is None:
        raise HTTPException(status_code=404, detail=f"Item {item_id} tidak ditemukan")
    if db.query(Kategori).filter(Kategori.id == item.kategori_id).first() is None:
        raise HTTPException(
            status_code=404, detail=f"Kategori {item.kategori_id} tidak ditemukan"
        )
    for kolom, nilai in item.model_dump().items():
        setattr(lama, kolom, nilai)
    db.commit()
    db.refresh(lama)
    return _ke_out(lama)


@app.delete("/item/{item_id}", status_code=204)
def hapus_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item {item_id} tidak ditemukan")
    db.delete(item)
    db.commit()
    return Response(status_code=204)
