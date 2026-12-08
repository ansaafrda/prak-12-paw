from sqlalchemy import CheckConstraint, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class Kategori(Base):
    """Tabel kategori: satu kategori punya banyak resep."""

    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    items: Mapped[list["Item"]] = relationship(back_populates="kategori")


class Item(Base):
    """Tabel item: satu baris = satu resep masakan Nusantara."""

    __tablename__ = "item"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    judul: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    kategori_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("kategori.id", ondelete="RESTRICT"), nullable=False
    )
    daerah_asal: Mapped[str] = mapped_column(String(100), nullable=False)
    waktu_masak: Mapped[int] = mapped_column(Integer, nullable=False)
    tingkat_kesulitan: Mapped[str] = mapped_column(String(10), nullable=False)

    kategori: Mapped[Kategori] = relationship(back_populates="items")

    __table_args__ = (
        CheckConstraint("waktu_masak > 0", name="item_waktu_masak_check"),
        CheckConstraint(
            "tingkat_kesulitan IN ('mudah', 'sedang', 'sulit')",
            name="item_tingkat_check",
        ),
    )
