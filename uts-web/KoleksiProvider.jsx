import { useCallback, useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

// API resep (uts-api/) di Praktikum 12. Ubah lewat VITE_API_URL bila perlu.
const API = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8001'

// Nama di form UTS tidak sama persis dengan nama di basis data:
// form memakai "Makanan" dan "tinggi", basis data memakai
// "Makanan Utama" dan "sulit". Dipetakan di sini supaya POST cocok.
const KATEGORI_FORM = { Makanan: 'Makanan Utama' }
const TINGKAT_FORM = { tinggi: 'sulit' }

// Bentuk item di API (snake_case, kategori_id) diubah ke bentuk
// yang dipakai halaman UTS (kategori berupa nama, daerahAsal).
function dariApi(item) {
  return {
    id: String(item.id),
    judul: item.judul,
    kategori: item.kategori,
    daerahAsal: item.daerah_asal,
    waktuMasak: item.waktu_masak,
    tingkatKesulitan: item.tingkat_kesulitan,
  }
}

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [kategori, setKategori] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  const muat = useCallback(async () => {
    setLoading(true)
    try {
      const [resItem, resKat] = await Promise.all([
        fetch(`${API}/item?batas=100`),
        fetch(`${API}/kategori`),
      ])
      if (!resItem.ok || !resKat.ok) throw new Error('Gagal memuat data dari API')
      setItems((await resItem.json()).map(dariApi))
      setKategori(await resKat.json())
      setError(null)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }, [])

  // Dulu data dibaca dari localStorage dan koleksi.json; sekarang dari API.
  useEffect(() => {
    muat()
  }, [muat])

  const tambah = async (form) => {
    const namaKategori = KATEGORI_FORM[form.kategori] ?? form.kategori
    const kat = kategori.find((k) => k.nama === namaKategori)
    if (!kat) throw new Error(`Kategori ${form.kategori} tidak dikenal API`)
    const res = await fetch(`${API}/item`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        judul: form.judul,
        kategori_id: kat.id,
        daerah_asal: form.daerahAsal,
        waktu_masak: Number(form.waktuMasak),
        tingkat_kesulitan: TINGKAT_FORM[form.tingkatKesulitan] ?? form.tingkatKesulitan,
      }),
    })
    const data = await res.json().catch(() => ({}))
    if (!res.ok) {
      throw new Error(
        typeof data.detail === 'string' ? data.detail : `Gagal menyimpan (status ${res.status})`,
      )
    }
    setItems((lama) => [...lama, dariApi(data)])
  }

  const hapus = async (id) => {
    const res = await fetch(`${API}/item/${id}`, { method: 'DELETE' })
    if (!res.ok && res.status !== 204) throw new Error(`Gagal menghapus (status ${res.status})`)
    setItems((lama) => lama.filter((item) => item.id !== String(id)))
  }

  return (
    <KoleksiContext.Provider value={{ items, loading, error, tambah, hapus }}>
      {children}
    </KoleksiContext.Provider>
  )
}
