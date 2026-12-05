import tkinter as tk
from tkinter import messagebox, ttk

from menu1_sekali_bayar import hitung_sekali_bayar
from menu2_cicilan import hitung_cicilan_bulanan
from menu3_perbandingan import bandingkan_pinjaman
from utils import format_rp


class SimulasiPinjamanApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simulasi Pinjaman & Analisis Bunga Efektif - DDP1")
        self.geometry("820x600")
        self.minsize(760, 540)

        style = ttk.Style(self)
        if "clam" in style.theme_names():
            style.theme_use("clam")

        header = ttk.Label(
            self,
            text="Simulator Pinjaman Keuangan (Pinjol, Cicilan Flat & Perbandingan)",
            font=("Segoe UI", 14, "bold"),
        )
        header.pack(pady=(12, 6))

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=14, pady=(0, 14))

        self.tab1 = ttk.Frame(notebook, padding=14)
        self.tab2 = ttk.Frame(notebook, padding=14)
        self.tab3 = ttk.Frame(notebook, padding=14)

        notebook.add(self.tab1, text="1. Pinjaman Sekali Bayar")
        notebook.add(self.tab2, text="2. Cicilan Bulanan (Flat & IRR)")
        notebook.add(self.tab3, text="3. Bandingkan Pinjol vs KTA/Koperasi")

        self._build_tab1()
        self._build_tab2()
        self._build_tab3()

    def _add_labeled_entry(self, parent, row, label_text, default_val=""):
        ttk.Label(parent, text=label_text).grid(row=row, column=0, sticky="w", pady=4, padx=(0, 10))
        entry = ttk.Entry(parent, width=24)
        entry.insert(0, str(default_val))
        entry.grid(row=row, column=1, sticky="w", pady=4)
        return entry

    # --- TAB 1: PINJAMAN SEKALI BAYAR ---
    def _build_tab1(self):
        form = ttk.LabelFrame(self.tab1, text="Parameter Pinjaman Sekali Bayar", padding=12)
        form.pack(fill="x")

        self.t1_pokok = self._add_labeled_entry(form, 0, "Pokok Pinjaman (Rp):", "3000000")
        self.t1_tenor = self._add_labeled_entry(form, 1, "Tenor (hari):", "14")
        self.t1_bunga = self._add_labeled_entry(form, 2, "Bunga per hari (%):", "0.4")
        self.t1_admin = self._add_labeled_entry(form, 3, "Biaya admin/platform (%):", "10")
        self.t1_telat = self._add_labeled_entry(form, 4, "Terlambat (hari, 0 jika tepat waktu):", "7")
        self.t1_denda = self._add_labeled_entry(form, 5, "Denda keterlambatan per hari (%):", "0.5")

        btn = ttk.Button(form, text="Hitung Simulasi", command=self._hitung_tab1)
        btn.grid(row=6, column=0, columnspan=2, sticky="w", pady=(10, 0))

        res_frame = ttk.LabelFrame(self.tab1, text="Rincian Hasil", padding=12)
        res_frame.pack(fill="both", expand=True, pady=(12, 0))

        self.t1_output = tk.Text(res_frame, height=11, font=("Consolas", 10), state="disabled", bg="#f8f9fa")
        self.t1_output.pack(fill="both", expand=True)

    def _hitung_tab1(self):
        try:
            hasil = hitung_sekali_bayar(
                float(self.t1_pokok.get()),
                int(self.t1_tenor.get()),
                float(self.t1_bunga.get()),
                float(self.t1_admin.get()),
                int(self.t1_telat.get()),
                float(self.t1_denda.get()),
            )
        except ValueError as err:
            messagebox.showerror("Input Tidak Valid", str(err))
            return

        teks = (
            f"Pokok pinjaman           : {format_rp(hasil['pokok'])}\n"
            f"Biaya admin (dipotong)   : {format_rp(hasil['biaya_admin'])}\n"
            f"Dana yang diterima       : {format_rp(hasil['dana_diterima'])}\n"
            f"Bunga ({hasil['tenor']} hari)          : {format_rp(hasil['bunga'])}\n"
            f"Denda ({hasil['telat']} hari telat)     : {format_rp(hasil['denda'])}\n"
            f"-----------------------------------------------------\n"
            f"TOTAL YANG HARUS DIBAYAR : {format_rp(hasil['total_bayar'])}\n"
            f"Biaya riil               : {format_rp(hasil['biaya_riil'])} ({hasil['persen_biaya_riil']:.1f}% dari dana diterima)\n"
            f"Bunga efektif/tahun      : {hasil['bunga_sederhana']:.0f}% (sederhana), {hasil['bunga_majemuk']:,.0f}% (majemuk)"
        )
        self.t1_output.config(state="normal")
        self.t1_output.delete("1.0", tk.END)
        self.t1_output.insert(tk.END, teks)
        self.t1_output.config(state="disabled")

    # --- TAB 2: CICILAN BULANAN (BUNGA FLAT & IRR) ---
    def _build_tab2(self):
        top = ttk.Frame(self.tab2)
        top.pack(fill="x")

        form = ttk.LabelFrame(top, text="Parameter Cicilan Flat", padding=10)
        form.pack(side="left", fill="y", padx=(0, 10))

        self.t2_pokok = self._add_labeled_entry(form, 0, "Pokok Pinjaman (Rp):", "5000000")
        self.t2_tenor = self._add_labeled_entry(form, 1, "Tenor (bulan):", "6")
        self.t2_bunga = self._add_labeled_entry(form, 2, "Bunga flat/bulan (%):", "3")
        self.t2_admin = self._add_labeled_entry(form, 3, "Biaya admin (%):", "5")

        ttk.Button(form, text="Hitung Jadwal & IRR", command=self._hitung_tab2).grid(
            row=4, column=0, columnspan=2, sticky="w", pady=(8, 0)
        )

        summary_box = ttk.LabelFrame(top, text="Ringkasan Biaya & IRR", padding=10)
        summary_box.pack(side="left", fill="both", expand=True)

        self.t2_summary = ttk.Label(
            summary_box,
            text="Klik 'Hitung Jadwal & IRR' untuk melihat hasil.",
            font=("Consolas", 10),
            justify="left",
        )
        self.t2_summary.pack(anchor="nw")

        table_frame = ttk.LabelFrame(self.tab2, text="Jadwal Cicilan Bulanan (Sisa Pokok Linear)", padding=10)
        table_frame.pack(fill="both", expand=True, pady=(10, 0))

        cols = ("bulan", "cicilan", "sisa_pokok", "sisa_kewajiban")
        self.t2_tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=10)
        self.t2_tree.heading("bulan", text="Bulan")
        self.t2_tree.heading("cicilan", text="Bayar Cicilan")
        self.t2_tree.heading("sisa_pokok", text="Sisa Pokok")
        self.t2_tree.heading("sisa_kewajiban", text="Sisa Kewajiban")

        for col in cols:
            self.t2_tree.column(col, anchor="center", width=160)

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.t2_tree.yview)
        self.t2_tree.configure(yscrollcommand=scrollbar.set)
        self.t2_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def _hitung_tab2(self):
        try:
            hasil = hitung_cicilan_bulanan(
                float(self.t2_pokok.get()),
                int(self.t2_tenor.get()),
                float(self.t2_bunga.get()),
                float(self.t2_admin.get()),
            )
        except ValueError as err:
            messagebox.showerror("Input Tidak Valid", str(err))
            return

        for item in self.t2_tree.get_children():
            self.t2_tree.delete(item)

        for row in hasil["jadwal"]:
            self.t2_tree.insert(
                "",
                tk.END,
                values=(
                    f"Bulan {row['bulan']}",
                    format_rp(row["cicilan"]),
                    format_rp(row["sisa_pokok"]),
                    format_rp(row["sisa_kewajiban"]),
                ),
            )

        self.t2_summary.config(
            text=(
                f"Dana diterima    : {format_rp(hasil['dana_diterima'])}\n"
                f"Total dibayar    : {format_rp(hasil['total_dibayar'])}\n"
                f"Total biaya riil : {format_rp(hasil['total_biaya_riil'])}\n"
                f"IRR Bulanan      : {hasil['irr_bulanan']:.2f}% / bulan\n"
                f"IRR Tahunan      : {hasil['irr_tahunan']:.2f}% / tahun"
            )
        )

    # --- TAB 3: PERBANDINGAN PINJAMAN ---
    def _build_tab3(self):
        form = ttk.LabelFrame(self.tab3, text="Parameter Perbandingan (Pinjol vs KTA vs Koperasi)", padding=10)
        form.pack(fill="x")

        ttk.Label(form, text="Pokok Pinjaman (Rp):").grid(row=0, column=0, sticky="w", padx=(0, 6))
        self.t3_pokok = ttk.Entry(form, width=18)
        self.t3_pokok.insert(0, "5000000")
        self.t3_pokok.grid(row=0, column=1, padx=(0, 16))

        ttk.Label(form, text="Tenor (bulan):").grid(row=0, column=2, sticky="w", padx=(0, 6))
        self.t3_tenor = ttk.Entry(form, width=10)
        self.t3_tenor.insert(0, "6")
        self.t3_tenor.grid(row=0, column=3, padx=(0, 16))

        ttk.Button(form, text="Bandingkan Sekarang", command=self._hitung_tab3).grid(row=0, column=4)

        rates_frame = ttk.Frame(form)
        rates_frame.grid(row=1, column=0, columnspan=5, sticky="w", pady=(10, 0))

        self.t3_entries = {}
        defaults = [
            ("Pinjol (0.3%/hari)", "9.0", "5.0"),
            ("KTA Bank", "1.2", "2.0"),
            ("Koperasi", "0.8", "1.0"),
        ]
        for idx, (nama, b_def, a_def) in enumerate(defaults):
            sub = ttk.LabelFrame(rates_frame, text=nama, padding=6)
            sub.grid(row=0, column=idx, padx=(0, 10))
            ttk.Label(sub, text="Bunga/bln (%):").grid(row=0, column=0, sticky="w")
            eb = ttk.Entry(sub, width=8)
            eb.insert(0, b_def)
            eb.grid(row=0, column=1, padx=4)

            ttk.Label(sub, text="Admin (%):").grid(row=1, column=0, sticky="w", pady=(4, 0))
            ea = ttk.Entry(sub, width=8)
            ea.insert(0, a_def)
            ea.grid(row=1, column=1, padx=4, pady=(4, 0))
            self.t3_entries[nama] = (eb, ea)

        table_frame = ttk.LabelFrame(self.tab3, text="Hasil Perbandingan", padding=10)
        table_frame.pack(fill="both", expand=True, pady=(10, 0))

        cols = ("jenis", "diterima", "cicilan", "total", "riil", "irr")
        self.t3_tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=5)
        headings = {
            "jenis": "Jenis Pinjaman",
            "diterima": "Dana Diterima",
            "cicilan": "Cicilan/Bulan",
            "total": "Total Bayar",
            "riil": "Biaya Riil",
            "irr": "IRR/Tahun",
        }
        for col, title in headings.items():
            self.t3_tree.heading(col, text=title)
            self.t3_tree.column(col, anchor="center", width=120)

        self.t3_tree.pack(fill="x")

        self.t3_rekomendasi = ttk.Label(
            table_frame,
            text="",
            font=("Segoe UI", 10, "bold"),
            foreground="#0f5132",
            wraplength=740,
        )
        self.t3_rekomendasi.pack(anchor="w", pady=(12, 0))

    def _hitung_tab3(self):
        try:
            pokok = float(self.t3_pokok.get())
            tenor = int(self.t3_tenor.get())
            skema = []
            for nama, (eb, ea) in self.t3_entries.items():
                skema.append((nama, float(eb.get()), float(ea.get())))
            hasil, rekomendasi = bandingkan_pinjaman(pokok, tenor, skema)
        except ValueError as err:
            messagebox.showerror("Input Tidak Valid", str(err))
            return

        for item in self.t3_tree.get_children():
            self.t3_tree.delete(item)

        for row in hasil:
            self.t3_tree.insert(
                "",
                tk.END,
                values=(
                    row["nama"],
                    format_rp(row["dana_diterima"]),
                    format_rp(row["cicilan"]),
                    format_rp(row["total_dibayar"]),
                    format_rp(row["biaya_riil"]),
                    f"{row['irr_tahunan']:.1f}%",
                ),
            )
        self.t3_rekomendasi.config(text=rekomendasi)


if __name__ == "__main__":
    app = SimulasiPinjamanApp()
    app.mainloop()
