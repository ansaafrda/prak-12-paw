# Bagian 4 No 1 — Rancangan tabel website UTS (Resep Masakan Nusantara)

Tema UTS Annisa Afrida (NIM 124140121): Resep Masakan Nusantara.
Data asal: `public/data/koleksi.json` di repo uts-paw — 12 resep dengan
kolom `judul`, `kategori`, `daerahAsal`, `waktuMasak`, `tingkatKesulitan`.
Dulu kategori hanya teks bebas di tiap resep; sekarang jadi tabel sendiri
supaya tidak ada salah ketik dan mudah dihitung.

## Tabel `kategori`

| Kolom | Tipe | Constraint | Alasan |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | identitas tiap kategori |
| `nama` | VARCHAR(50) | UNIQUE, NOT NULL | nama kategori tidak boleh sama, mis. "Kudapan" hanya satu baris |
| `deskripsi` | TEXT | boleh kosong | penjelasan singkat kategori |

Isi awal (4 baris): Makanan Utama, Kudapan, Sambal, Minuman.

## Tabel `item` (satu baris = satu resep)

| Kolom | Tipe | Constraint | Alasan |
|---|---|---|---|
| `id` | SERIAL | PRIMARY KEY | identitas tiap resep |
| `judul` | VARCHAR(100) | UNIQUE, NOT NULL | judul resep tidak boleh duplikat |
| `kategori_id` | INT | NOT NULL, REFERENCES kategori(id) ON DELETE RESTRICT | resep wajib punya kategori; kategori yang masih dipakai tidak boleh dihapus |
| `daerah_asal` | VARCHAR(100) | NOT NULL | asal daerah resep, mis. "Bandung, Jawa Barat" |
| `waktu_masak` | INT | NOT NULL, CHECK (waktu_masak > 0) | durasi menit, harus positif |
| `tingkat_kesulitan` | VARCHAR(10) | NOT NULL, CHECK IN ('mudah', 'sedang', 'sulit') | hanya tiga nilai yang dipakai aplikasi |

## Relasi

```
kategori (1) ───< item (n)
kategori.id ──> item.kategori_id
```

Satu kategori punya banyak resep; satu resep punya tepat satu kategori.
Contoh: kategori "Kudapan" berisi Seblak, Sagu Lempeng, Bika Ambon, Pempek.
