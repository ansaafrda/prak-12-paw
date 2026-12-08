# Website UTS memakai fetch ke API (Bagian 4 No 3)

Dua berkas ini adalah versi baru dari berkas yang sama namanya di repo
uts-paw (`app/src/context/KoleksiProvider.jsx` dan `app/src/pages/Tambah.jsx`).
Salin keduanya ke repo uts-paw, menimpa berkas lama, lalu jalankan API
resep (`uts-api/`, port 8001) sebelum menjalankan website.

## Yang berubah

| Sebelum (UTS) | Sesudah (Praktikum 12) |
|---|---|
| Data dibaca dari `public/data/koleksi.json` lalu disimpan di `localStorage` (`uts-paw-koleksi`) | Data dibaca dari `GET http://127.0.0.1:8001/item` lewat `fetch` |
| `tambah()` menambah ke state lokal dan `localStorage` | `tambah()` mengirim `POST /item`, lalu menambah hasilnya ke state |
| `hapus()` menghapus dari state lokal | `hapus()` mengirim `DELETE /item/{id}`, lalu menghapus dari state |
| `simpan()` di Tambah.jsx langsung pindah halaman | `simpan()` menunggu POST selesai; bila API membalas galat (mis. 409 judul sudah ada), pesannya tampil di formulir dan halaman tidak pindah |

Halaman lain (Beranda, Koleksi, Detail, Statistik, Tentang) tidak diubah:
mereka tetap memakai `useKoleksi()` dengan bentuk data yang sama
(`{ id, judul, kategori, daerahAsal, waktuMasak, tingkatKesulitan }`).

## Pemetaan nama

Form UTS memakai nama yang sedikit berbeda dengan basis data, jadi
`KoleksiProvider.jsx` memetakannya: kategori form `"Makanan"` menjadi
`"Makanan Utama"`, dan tingkat kesulitan `"tinggi"` menjadi `"sulit"`.

## Menjalankan

```bash
# Terminal 1: API resep (dari repo ini)
cd uts-api && fastapi dev main.py --port 8001

# Terminal 2: website UTS (dari repo uts-paw, setelah menyalin 2 berkas ini)
cd app && npm install && npm run dev   # http://localhost:5173
```

CORS di API sudah mengizinkan `http://localhost:5173` (Vite) dan
`http://localhost:3000` (Next.js). Data yang ditambah/dihapus di website
sekarang tersimpan di PostgreSQL, sehingga teman yang membuka website
dari laptop lain melihat koleksi yang sama.
