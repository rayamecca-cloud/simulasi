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
#dana diterima = pokok pinjaman - (pokok pinjaman * biaya admin)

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
```

### Menu 2: Cicilan bulanan (bunga flat)

Input:
```
Pilih menu: 2
Pokok pinjaman (Rp): 5000000
Tenor (bulan): 6
Bunga flat per bulan (%): 3
Biaya admin (% dari pokok): 5
```
Output:

#sisa kewajiban = seluruh uang yang harus disetorkan, pokok utang + bunganya

#sisa pokok = uang dipinjam yang belum dilunasi

#dana diterima = pokok pinjaman - (pokok pinjaman * biaya admin)

#total dibayar = jumlah seluruh cicilan yang disetorkan selama masa tenor

#total biaya riil = selisih dari uang yang disetorkan selama cicilan dengan uang yang benar benar diterima
```
Bulan 1: bayar Rp983.333, sisa pokok Rp4.166.667, sisa kewajiban Rp4.916.667
Bulan 2: bayar Rp983.333, sisa pokok Rp3.333.333, sisa kewajiban Rp3.933.333
Bulan 3: bayar Rp983.333, sisa pokok Rp2.500.000, sisa kewajiban Rp2.950.000
Bulan 4: bayar Rp983.333, sisa pokok Rp1.666.667, sisa kewajiban Rp1.966.667
Bulan 5: bayar Rp983.333, sisa pokok Rp833.333, sisa kewajiban Rp983.333
Bulan 6: bayar Rp983.333, sisa pokok Rp0, sisa kewajiban Rp0
(sisa pokok dihitung linear)

Dana diterima       : Rp4.750.000
Total dibayar       : Rp5.900.000
Total biaya riil    : Rp1.150.000
```
