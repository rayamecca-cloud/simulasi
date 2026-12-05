from utils import format_rp, hitung_irr_bulanan, input_float, input_int


def hitung_cicilan_bulanan(pokok, tenor, bunga_flat_persen, admin_persen):
    if pokok <= 0:
        raise ValueError("Pokok pinjaman harus lebih dari 0.")
    if tenor <= 0:
        raise ValueError("Tenor harus minimal 1 bulan.")
    if admin_persen < 0 or admin_persen >= 100:
        raise ValueError("Biaya admin harus antara 0% dan kurang dari 100%.")
    if bunga_flat_persen < 0:
        raise ValueError("Bunga flat tidak boleh negatif.")

    biaya_admin = pokok * (admin_persen / 100)
    dana_diterima = pokok - biaya_admin

    cicilan_pokok = pokok / tenor
    bunga_bulanan = pokok * (bunga_flat_persen / 100)
    cicilan_bulanan = cicilan_pokok + bunga_bulanan

    total_dibayar = cicilan_bulanan * tenor
    total_biaya_riil = total_dibayar - dana_diterima

    irr_bulanan = hitung_irr_bulanan(dana_diterima, cicilan_bulanan, tenor)
    irr_tahunan = ((1 + irr_bulanan) ** 12 - 1) * 100

    jadwal = []
    for bulan in range(1, tenor + 1):
        if bulan == tenor:
            sisa_pokok = 0.0
            sisa_kewajiban = 0.0
        else:
            sisa_pokok = max(0.0, pokok - (cicilan_pokok * bulan))
            sisa_kewajiban = max(0.0, total_dibayar - (cicilan_bulanan * bulan))

        jadwal.append({
            "bulan": bulan,
            "cicilan": cicilan_bulanan,
            "sisa_pokok": sisa_pokok,
            "sisa_kewajiban": sisa_kewajiban,
        })

    return {
        "jadwal": jadwal,
        "dana_diterima": dana_diterima,
        "total_dibayar": total_dibayar,
        "total_biaya_riil": total_biaya_riil,
        "irr_bulanan": irr_bulanan * 100,
        "irr_tahunan": irr_tahunan,
    }


def jalankan_menu_2():
    print("\n--- Menu 2: Cicilan Bulanan (Bunga Flat) ---")
    pokok = input_float("Pokok pinjaman (Rp): ", min_val=1)
    tenor = input_int("Tenor (bulan): ", min_val=1)
    bunga_flat_persen = input_float("Bunga flat per bulan (%): ", min_val=0)
    admin_persen = input_float("Biaya admin (% dari pokok): ", min_val=0)

    try:
        hasil = hitung_cicilan_bulanan(pokok, tenor, bunga_flat_persen, admin_persen)
    except ValueError as err:
        print(f"Error: {err}")
        return

    print("\n=== JADWAL CICILAN BULANAN ===")
    for row in hasil["jadwal"]:
        print(
            f"Bulan {row['bulan']}: bayar {format_rp(row['cicilan'])}, "
            f"sisa pokok {format_rp(row['sisa_pokok'])}, "
            f"sisa kewajiban {format_rp(row['sisa_kewajiban'])}"
        )

    print("(sisa pokok dihitung linear)")
    print(f"Dana diterima           : {format_rp(hasil['dana_diterima'])}")
    print(f"Total dibayar           : {format_rp(hasil['total_dibayar'])}")
    print(f"Total biaya riil        : {format_rp(hasil['total_biaya_riil'])}")
    print(f"Bunga efektif (IRR)     : {hasil['irr_bulanan']:.2f}%/bulan | {hasil['irr_tahunan']:.2f}%/tahun")
