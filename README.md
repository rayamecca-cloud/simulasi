# simulasi
PROJEK DDP1
## Fitur

1. **Pinjaman sekali bayar**: dana yang benar-benar diterima, bunga, denda telat, total tagihan, dan bunga efektif tahunan.
2. **Cicilan bulanan (bunga flat)**: jadwal cicilan dan bunga efektif sebenarnya (metode IRR).
3. **Bandingkan dengan pinjaman lain**: pinjol vs KTA/koperasi untuk jumlah dan durasi yang sama.

contoh ; 
### Menu 1: Pinjaman sekali bayar
Input:

#tenor = jangka waktu pelunasan
``` 
Pilih menu: 1
Pokok pinjaman (Rp) [2000000]: 3000000
Tenor (hari) : 14
Bunga per hari (%) : 0.4
Biaya admin/platform (% dari pokok) : 10
Terlambat berapa hari? (0 jika tepat waktu): 7
Denda per hari keterlambatan (%) : 0.5

```
Output:

#Bunga efektif sederhana = Biaya dikalikan jumlah periode dalam setahun, tanpa bunga berbunga

#Biaya riil = selisih antara uang yang bener bener dterima dan total uang yang harus dikembalikan

#Bunga efektif majemuk = Dihitung seolah pinjaman diulang terus dan bunga periode sebelumnya ikut dibungakan.
```
Pokok pinjaman        : Rp3.000.000
Biaya admin (dipotong): Rp300.000
Dana yang diterima    : Rp2.700.000
Bunga (14 hari)         : Rp168.000
Denda (7 hari telat)   : Rp105.000
TOTAL YANG HARUS DIBAYAR: Rp3.573.000
Biaya riil            : Rp873.000 (32.3% dari dana diterima)
Bunga efektif/tahun   : 562% (sederhana), 12,923% (majemuk)

