from sqlalchemy import CheckConstraint, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Matkul(Base):
    """Tabel matkul: id, kode, nama, sks (cocok dengan schema.sql)."""

    __tablename__ = "matkul"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(Text, nullable=False)  # TEXT seperti schema.sql
    sks: Mapped[int] = mapped_column(Integer, nullable=False)
    # Bagian 3 No 2 (pengayaan): kolom deskripsi, ditambah lewat migrasi Alembic.
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    __table_args__ = (
        CheckConstraint("sks BETWEEN 1 AND 6", name="matkul_sks_check"),
    )
