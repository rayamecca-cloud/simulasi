def format_rp(nominal):
    return f"Rp{round(nominal):,}".replace(",", ".")


def input_float(prompt, default=None, min_val=0.0):
    while True:
        raw = input(prompt).strip()
        if raw == "" and default is not None:
            return float(default)
        try:
            val = float(raw)
            if val < min_val:
                print(f"Input minimal {min_val}.")
                continue
            return val
        except ValueError:
            print("Masukkan angka yang valid.")


def input_int(prompt, default=None, min_val=0):
    while True:
        raw = input(prompt).strip()
        if raw == "" and default is not None:
            return int(default)
        try:
            val = int(raw)
            if val < min_val:
                print(f"Input minimal {min_val}.")
                continue
            return val
        except ValueError:
            print("Masukkan bilangan bulat yang valid.")


def hitung_irr_bulanan(dana_diterima, cicilan_bulanan, tenor_bulan):
    """Menghitung IRR bulanan menggunakan metode bisection."""
    if dana_diterima <= 0 or tenor_bulan <= 0:
        return 0.0
    if cicilan_bulanan * tenor_bulan <= dana_diterima:
        return 0.0

    def npv(rate):
        total = dana_diterima
        for t in range(1, tenor_bulan + 1):
            total -= cicilan_bulanan / ((1 + rate) ** t)
        return total

    low = 0.0
    high = 10.0
    while npv(high) < 0:
        high *= 2

    for _ in range(100):
        mid = (low + high) / 2
        if npv(mid) < 0:
            low = mid
        else:
            high = mid

    return (low + high) / 2
