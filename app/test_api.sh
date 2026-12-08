#!/bin/bash
# Uji API KRS PostgreSQL di http://127.0.0.1:8000 — jalankan saat server menyala.
B=http://127.0.0.1:8000
t() { echo; echo "=== $1 ==="; shift; "$@"; }
t "1. GET /" curl -s $B/
t "2. GET /matkul (batas bawaan 5+A=6)" curl -s $B/matkul
t "3. GET /matkul?sks=3" curl -s "$B/matkul?sks=3"
t "4. GET /matkul/IF25-22014" curl -s -w "\nHTTP %{http_code}\n" $B/matkul/IF25-22014
t "5. GET /matkul/IF25-99999 (404)" curl -s -w "\nHTTP %{http_code}\n" $B/matkul/IF25-99999
t "6. GET /matkul?sks=tiga (422)" curl -s -w "\nHTTP %{http_code}\n" "$B/matkul?sks=tiga"
t "7. GET /halo/Annisa" curl -s $B/halo/Annisa
t "8. POST /matkul valid (201)" curl -s -w "\nHTTP %{http_code}\n" -X POST $B/matkul -H "Content-Type: application/json" -d '{"kode":"IF25-21030","nama":"Kecerdasan Buatan","sks":3,"deskripsi":"Mata kuliah pilihan"}'
t "9. POST /matkul kode sudah ada (409)" curl -s -w "\nHTTP %{http_code}\n" -X POST $B/matkul -H "Content-Type: application/json" -d '{"kode":"IF25-21030","nama":"Kecerdasan Buatan","sks":3}'
t "10. POST body salah SKS 9 (422)" curl -s -w "\nHTTP %{http_code}\n" -X POST $B/matkul -H "Content-Type: application/json" -d '{"kode":"IF25-21040","nama":"Rekayasa Perangkat Lunak","sks":9}'
t "11. PUT /matkul/IF25-21030 (200)" curl -s -w "\nHTTP %{http_code}\n" -X PUT $B/matkul/IF25-21030 -H "Content-Type: application/json" -d '{"kode":"IF25-21030","nama":"Kecerdasan Buatan","sks":2,"deskripsi":"Mata kuliah pilihan"}'
t "12. PUT /matkul/IF25-99999 (404)" curl -s -w "\nHTTP %{http_code}\n" -X PUT $B/matkul/IF25-99999 -H "Content-Type: application/json" -d '{"kode":"IF25-99999","nama":"Tidak Ada","sks":3}'
t "13. DELETE /matkul/IF25-21030 (204)" curl -s -w "\nHTTP %{http_code}\n" -X DELETE $B/matkul/IF25-21030
t "14. DELETE lagi (404)" curl -s -w "\nHTTP %{http_code}\n" -X DELETE $B/matkul/IF25-21030
t "15. GET /matkul akhir" curl -s $B/matkul
t "16. CORS Origin http://localhost:3000" curl -s -i -H "Origin: http://localhost:3000" $B/matkul | head -n 10
