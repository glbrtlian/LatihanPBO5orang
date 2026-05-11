# ============================================================
# Program 3 — MELANGGAR LSP (Liskov Substitution Principle)
# Konteks: Sistem Pembayaran Kantin Kampus
#
# MASALAH: SubClass COD mewarisi MetodePembayaran yang
# berjanji bisa refund(), lalu melempar NotImplementedError.
# Fungsi yang mengharapkan MetodePembayaran akan CRASH
# jika menerima COD.
# ============================================================


class MetodePembayaran:
    """Base class — menjanjikan bayar() DAN refund()."""

    def bayar(self, jumlah: float) -> str:
        raise NotImplementedError

    def refund(self, jumlah: float) -> str:
        raise NotImplementedError

    def nama(self) -> str:
        return self.__class__.__name__


class TransferBank(MetodePembayaran):
    def bayar(self, jumlah: float) -> str:
        return f"[Transfer] Membayar Rp{jumlah:,.0f} via rekening bank."

    def refund(self, jumlah: float) -> str:
        return f"[Transfer] Refund Rp{jumlah:,.0f} ke rekening asal."


class QrisDigital(MetodePembayaran):
    def bayar(self, jumlah: float) -> str:
        return f"[QRIS] Scan & bayar Rp{jumlah:,.0f}."

    def refund(self, jumlah: float) -> str:
        return f"[QRIS] Refund Rp{jumlah:,.0f} ke dompet digital."


class COD(MetodePembayaran):
    def bayar(self, jumlah: float) -> str:
        return f"[COD] Bayar tunai Rp{jumlah:,.0f} ke kurir."

    def refund(self, jumlah: float) -> str:
        # MELANGGAR KONTRAK PARENT — parent janji bisa refund!
        raise NotImplementedError(
            "COD tidak mendukung refund otomatis. "
            "Hubungi admin secara manual."
        )


def proses_pembayaran(metode: MetodePembayaran, jumlah: float):
    """Fungsi ini percaya kontrak MetodePembayaran."""
    print(metode.bayar(jumlah))


def proses_refund(metode: MetodePembayaran, jumlah: float):
    """Fungsi ini juga percaya kontrak MetodePembayaran — akan CRASH jika COD!"""
    print(metode.refund(jumlah))


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 3 — NON SOLID (Melanggar LSP)")
    print("=" * 55)

    transfer = TransferBank()
    qris     = QrisDigital()
    cod      = COD()

    print("\n--- Proses Pembayaran ---")
    proses_pembayaran(transfer, 85_000)
    proses_pembayaran(qris,     85_000)
    proses_pembayaran(cod,      85_000)    # OK — bayar bisa

    print("\n--- Proses Refund ---")
    proses_refund(transfer, 85_000)        # OK
    proses_refund(qris,     85_000)        # OK

    print("\n[MASALAH] Baris berikut akan CRASH:")
    try:
        proses_refund(cod, 85_000)         # CRASH!
    except NotImplementedError as e:
        print(f"  NotImplementedError: {e}")

    print("\n[MASALAH]")
    print("- proses_refund() tidak bisa percaya kontrak MetodePembayaran.")
    print("- Setiap caller harus tambah isinstance(metode, COD) check.")
    print("- Hierarki class tidak sound — subclass break parent contract.")
