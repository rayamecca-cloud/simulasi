from utils import format_rp, hitung_irr_bulanan, input_float, input_int


def hitung_profil_pinjaman(nama, pokok, tenor, bunga_persen, admin_persen):
    if pokok <= 0 or tenor <= 0:
        raise ValueError("Pokok pinjaman dan tenor harus lebih dari 0.")
    if admin_persen < 0 or admin_persen >= 100 or bunga_persen < 0:
        raise ValueError("Persentase bunga atau admin tidak valid.")

    biaya_admin = pokok * (admin_persen / 100)
    dana_diterima = pokok - biaya_admin
    cicilan_bulanan = (pokok / tenor) + (pokok * (bunga_persen / 100))
    total_dibayar = cicilan_bulanan * tenor
    biaya_riil = total_dibayar - dana_diterima
    irr_bulanan = hitung_irr_bulanan(dana_diterima, cicilan_bulanan, tenor)
    irr_tahunan = ((1 + irr_bulanan) ** 12 - 1) * 100

    return {
        "nama": nama,
        "dana_diterima": dana_diterima,
        "cicilan": cicilan_bulanan,
        "total_dibayar": total_dibayar,
        "biaya_riil": biaya_riil,
        "irr_tahunan": irr_tahunan,
    }


def bandingkan_pinjaman(pokok, tenor, daftar_skema):
    hasil = [
        hitung_profil_pinjaman(nama, pokok, tenor, bunga, admin)
        for nama, bunga, admin in daftar_skema
    ]
    termurah = min(hasil, key=lambda x: x["biaya_riil"])
    termahal = max(hasil, key=lambda x: x["biaya_riil"])
    selisih = termahal["biaya_riil"] - termurah["biaya_riil"]
    rekomendasi = (
        f"Rekomendasi: {termurah['nama']} paling hemat dengan selisih biaya riil "
        f"{format_rp(selisih)} dibanding {termahal['nama']}."
    )
    return hasil, rekomendasi


def jalankan_menu_3():
    print("\n--- Menu 3: Bandingkan Pinjol vs KTA vs Koperasi ---")
    pokok = input_float("Pokok pinjaman (Rp) [5000000]: ", default=5000000, min_val=1)
    tenor = input_int("Tenor (bulan) [6]: ", default=6, min_val=1)
    pakai_default = input("Gunakan tarif standar pasar? (y/n) [y]: ").strip().lower()

    if pakai_default in ("", "y"):
        skema = [
            ("Pinjol (0.3%/hari)", 9.0, 5.0),
            ("KTA Bank", 1.2, 2.0),
            ("Koperasi", 0.8, 1.0),
        ]
    else:
        skema = []
        for label in ("Pinjol", "KTA Bank", "Koperasi"):
            print(f"\nInput tarif {label}:")
            bunga = input_float(f"  Bunga flat per bulan {label} (%): ", min_val=0)
            admin = input_float(f"  Biaya admin {label} (%): ", min_val=0)
            skema.append((label, bunga, admin))

    try:
        hasil, rekomendasi = bandingkan_pinjaman(pokok, tenor, skema)
    except ValueError as err:
        print(f"Error: {err}")
        return

    print(f"\n=== PERBANDINGAN PINJAMAN ({format_rp(pokok)} | {tenor} BULAN) ===")
    header = f"{'Jenis':<20} | {'Dana Diterima':<14} | {'Cicilan/Bln':<13} | {'Total Bayar':<14} | {'Biaya Riil':<13} | {'IRR/Thn':<9}"
    print(header)
    print("-" * len(header))
    for item in hasil:
        print(
            f"{item['nama']:<20} | "
            f"{format_rp(item['dana_diterima']):<14} | "
            f"{format_rp(item['cicilan']):<13} | "
            f"{format_rp(item['total_dibayar']):<14} | "
            f"{format_rp(item['biaya_riil']):<13} | "
            f"{item['irr_tahunan']:>7.1f}%"
        )
    print(f"\n{rekomendasi}")
