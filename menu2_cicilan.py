from utils import format_rp, hitung_irr_bulanan, input_float, input_int


def jalankan_menu_2():
    print("\n--- Menu 2: Cicilan Bulanan (Bunga Flat) ---")
    pokok = input_float("Pokok pinjaman (Rp): ", min_val=1)
    tenor = input_int("Tenor (bulan): ", min_val=1)
    bunga_flat_persen = input_float("Bunga flat per bulan (%): ", min_val=0)
    admin_persen = input_float("Biaya admin (% dari pokok): ", min_val=0)

    if admin_persen >= 100:
        print("Biaya admin tidak boleh 100% atau lebih.")
        return

    biaya_admin = pokok * (admin_persen / 100)
    dana_diterima = pokok - biaya_admin

    cicilan_pokok = pokok / tenor
    bunga_bulanan = pokok * (bunga_flat_persen / 100)
    cicilan_bulanan = cicilan_pokok + bunga_bulanan

    total_dibayar = cicilan_bulanan * tenor
    total_biaya_riil = total_dibayar - dana_diterima

    irr_bulanan = hitung_irr_bulanan(dana_diterima, cicilan_bulanan, tenor)
    irr_tahunan_efektif = ((1 + irr_bulanan) ** 12 - 1) * 100

    print("\n=== JADWAL CICILAN BULANAN ===")
    for bulan in range(1, tenor + 1):
        if bulan == tenor:
            sisa_pokok = 0.0
            sisa_kewajiban = 0.0
        else:
            sisa_pokok = max(0.0, pokok - (cicilan_pokok * bulan))
            sisa_kewajiban = max(0.0, total_dibayar - (cicilan_bulanan * bulan))

        print(
            f"Bulan {bulan}: bayar {format_rp(cicilan_bulanan)}, "
            f"sisa pokok {format_rp(sisa_pokok)}, "
            f"sisa kewajiban {format_rp(sisa_kewajiban)}"
        )

    print("(sisa pokok dihitung linear)")
    print(f"Dana diterima           : {format_rp(dana_diterima)}")
    print(f"Total dibayar           : {format_rp(total_dibayar)}")
    print(f"Total biaya riil        : {format_rp(total_biaya_riil)}")
    print(f"Bunga efektif (IRR)     : {irr_bulanan * 100:.2f}%/bulan | {irr_tahunan_efektif:.2f}%/tahun")
