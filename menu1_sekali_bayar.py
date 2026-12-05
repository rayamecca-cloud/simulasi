from utils import format_rp, input_float, input_int


def hitung_sekali_bayar(pokok, tenor, bunga_persen, admin_persen, telat=0, denda_persen=0.0):
    if pokok <= 0:
        raise ValueError("Pokok pinjaman harus lebih dari 0.")
    if tenor <= 0:
        raise ValueError("Tenor harus minimal 1 hari.")
    if admin_persen < 0 or admin_persen >= 100:
        raise ValueError("Biaya admin harus antara 0% dan kurang dari 100%.")
    if bunga_persen < 0 or telat < 0 or denda_persen < 0:
        raise ValueError("Bunga, hari telat, dan denda tidak boleh negatif.")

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

    return {
        "pokok": pokok,
        "tenor": tenor,
        "telat": telat,
        "biaya_admin": biaya_admin,
        "dana_diterima": dana_diterima,
        "bunga": bunga,
        "denda": denda,
        "total_bayar": total_bayar,
        "biaya_riil": biaya_riil,
        "persen_biaya_riil": rasio_biaya * 100,
        "bunga_sederhana": bunga_sederhana,
        "bunga_majemuk": bunga_majemuk,
    }


def jalankan_menu_1():
    print("\n--- Menu 1: Pinjaman Sekali Bayar ---")
    pokok = input_float("Pokok pinjaman (Rp) [2000000]: ", default=2000000, min_val=1)
    tenor = input_int("Tenor (hari): ", min_val=1)
    bunga_persen = input_float("Bunga per hari (%): ", min_val=0)
    admin_persen = input_float("Biaya admin/platform (% dari pokok): ", min_val=0)
    telat = input_int("Terlambat berapa hari? (0 jika tepat waktu): ", default=0, min_val=0)
    denda_persen = input_float("Denda per hari keterlambatan (%): ", default=0, min_val=0)

    try:
        hasil = hitung_sekali_bayar(pokok, tenor, bunga_persen, admin_persen, telat, denda_persen)
    except ValueError as err:
        print(f"Error: {err}")
        return

    print("\n=== HASIL SIMULASI PINJAMAN SEKALI BAYAR ===")
    print(f"Pokok pinjaman          : {format_rp(hasil['pokok'])}")
    print(f"Biaya admin (dipotong)  : {format_rp(hasil['biaya_admin'])}")
    print(f"Dana yang diterima      : {format_rp(hasil['dana_diterima'])}")
    print(f"Bunga ({hasil['tenor']} hari)         : {format_rp(hasil['bunga'])}")
    print(f"Denda ({hasil['telat']} hari telat)    : {format_rp(hasil['denda'])}")
    print(f"TOTAL YANG HARUS DIBAYAR: {format_rp(hasil['total_bayar'])}")
    print(f"Biaya riil              : {format_rp(hasil['biaya_riil'])} ({hasil['persen_biaya_riil']:.1f}% dari dana diterima)")
    print(f"Bunga efektif/tahun     : {hasil['bunga_sederhana']:.0f}% (sederhana), {hasil['bunga_majemuk']:,.0f}% (majemuk)")
