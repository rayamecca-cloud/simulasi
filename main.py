import sys


def run_cli():
    from menu1_sekali_bayar import jalankan_menu_1
    from menu2_cicilan import jalankan_menu_2
    from menu3_perbandingan import jalankan_menu_3

    while True:
        print("\n=== SIMULASI PINJAMAN (DDP1) ===")
        print("1. Pinjaman sekali bayar")
        print("2. Cicilan bulanan (bunga flat)")
        print("3. Bandingkan dengan pinjaman lain (Pinjol vs KTA/Koperasi)")
        print("0. Keluar")

        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            jalankan_menu_1()
        elif pilihan == "2":
            jalankan_menu_2()
        elif pilihan == "3":
            jalankan_menu_3()
        elif pilihan == "0":
            print("Terima kasih.")
            break
        else:
            print("Pilihan tidak valid.")


def main():
    if "--cli" in sys.argv:
        run_cli()
        return

    try:
        from gui import SimulasiPinjamanApp
        app = SimulasiPinjamanApp()
        app.mainloop()
    except ImportError:
        print("Modul tkinter tidak ditemukan. Menjalankan mode CLI...")
        run_cli()


if __name__ == "__main__":
    main()
