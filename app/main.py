"""API KRS dengan PostgreSQL — Praktikum 12 Bagian 3.

Annisa Afrida — NIM 124140121 (A = 1, B = 2).
Data tidak lagi di list Python (P11), melainkan di tabel matkul
pada basis data krs_124140121, diakses lewat SQLAlchemy.

Jalankan dari folder app/:
    fastapi dev main.py
Lalu buka http://127.0.0.1:8000/docs
"""

from fastapi import Depends, FastAPI, HTTPException, Query, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_db
from models import Matkul

BATAS_BAWAAN = 5 + 1  # 5 + A, A = 1

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulIn(BaseModel):
    """Body untuk POST/PUT: kode berpola IF00-00000, nama min. 3 huruf, SKS 1-6."""

    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$", examples=["IF25-22014"])
    nama: str = Field(min_length=3, examples=["Pengembangan Aplikasi Web"])
    sks: int = Field(ge=1, le=6, examples=[3])
    deskripsi: str | None = Field(default=None, examples=["Mata kuliah wajib"])


class MatkulOut(MatkulIn):
    id: int


def _ke_out(m: Matkul) -> MatkulOut:
    return MatkulOut(
        id=m.id, kode=m.kode, nama=m.nama, sks=m.sks, deskripsi=m.deskripsi
    )


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}


@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(
    sks: int | None = Query(default=None, ge=1, le=6),
    batas: int = Query(default=BATAS_BAWAAN, ge=1),
    db: Session = Depends(get_db),
):
    query = db.query(Matkul).order_by(Matkul.kode)
    if sks is not None:
        query = query.filter(Matkul.sks == sks)
    return [_ke_out(m) for m in query.limit(batas).all()]


@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.query(Matkul).filter(Matkul.kode == kode).first()
    if matkul is None:
        raise HTTPException(
            status_code=404, detail=f"Mata kuliah dengan kode {kode} tidak ditemukan"
        )
    return _ke_out(matkul)


@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}!"}


@app.post("/matkul", response_model=MatkulOut, status_code=201)
def tambah_matkul(matkul: MatkulIn, db: Session = Depends(get_db)):
    if db.query(Matkul).filter(Matkul.kode == matkul.kode).first() is not None:
        raise HTTPException(
            status_code=409, detail=f"Mata kuliah dengan kode {matkul.kode} sudah ada"
        )
    baru = Matkul(**matkul.model_dump())
    db.add(baru)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409, detail=f"Mata kuliah dengan kode {matkul.kode} sudah ada"
        )
    db.refresh(baru)
    return _ke_out(baru)


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, matkul: MatkulIn, db: Session = Depends(get_db)):
    lama = db.query(Matkul).filter(Matkul.kode == kode).first()
    if lama is None:
        raise HTTPException(
            status_code=404, detail=f"Mata kuliah dengan kode {kode} tidak ditemukan"
        )
    lama.nama = matkul.nama
    lama.sks = matkul.sks
    lama.deskripsi = matkul.deskripsi
    db.commit()
    db.refresh(lama)
    return _ke_out(lama)


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.query(Matkul).filter(Matkul.kode == kode).first()
    if matkul is None:
        raise HTTPException(
            status_code=404, detail=f"Mata kuliah dengan kode {kode} tidak ditemukan"
        )
    db.delete(matkul)
    db.commit()
    return Response(status_code=204)
