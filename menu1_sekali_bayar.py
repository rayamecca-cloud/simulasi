from utils import format_rp, input_float, input_int


def jalankan_menu_1():
    print("\n--- Menu 1: Pinjaman Sekali Bayar ---")
    pokok = input_float("Pokok pinjaman (Rp) [2000000]: ", default=2000000, min_val=1)
    tenor = input_int("Tenor (hari): ", min_val=1)
    bunga_persen = input_float("Bunga per hari (%): ", min_val=0)
    admin_persen = input_float("Biaya admin/platform (% dari pokok): ", min_val=0)
    telat = input_int("Terlambat berapa hari? (0 jika tepat waktu): ", default=0, min_val=0)
    denda_persen = input_float("Denda per hari keterlambatan (%): ", default=0, min_val=0)

    if admin_persen >= 100:
        print("Biaya admin tidak boleh 100% atau lebih.")
        return

    biaya_admin = pokok * (admin_persen / 100)
    dana_diterima = pokok - biaya_admin
    bunga = pokok * (bunga_persen / 100) * tenor
    denda = pokok * (denda_persen / 100) * telat

    total_bayar = pokok + biaya_admin + bunga + denda
    biaya_riil = total_bayar - dana_diterima
    rasio_biaya = biaya_riil / dana_diterima

    total_hari = tenor + telat
    bunga_sederhana = rasio_biaya * (365 / total_hari) * 100
    bunga_majemuk = ((1 + rasio_biaya) ** (365 / total_hari) - 1) * 100

    print("\n=== HASIL SIMULASI PINJAMAN SEKALI BAYAR ===")
    print(f"Pokok pinjaman          : {format_rp(pokok)}")
    print(f"Biaya admin (dipotong)  : {format_rp(biaya_admin)}")
    print(f"Dana yang diterima      : {format_rp(dana_diterima)}")
    print(f"Bunga ({tenor} hari)         : {format_rp(bunga)}")
    print(f"Denda ({telat} hari telat)    : {format_rp(denda)}")
    print(f"TOTAL YANG HARUS DIBAYAR: {format_rp(total_bayar)}")
    print(f"Biaya riil              : {format_rp(biaya_riil)} ({rasio_biaya * 100:.1f}% dari dana diterima)")
    print(f"Bunga efektif/tahun     : {bunga_sederhana:.0f}% (sederhana), {bunga_majemuk:,.0f}% (majemuk)")
