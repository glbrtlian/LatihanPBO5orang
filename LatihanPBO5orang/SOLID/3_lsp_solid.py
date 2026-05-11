# ============================================================
# Program 3 — MENERAPKAN LSP (Liskov Substitution Principle)
# Konteks: Sistem Pembayaran Kantin Kampus (Refactor dari non_solid/3)
#
# SOLUSI: Pisah hierarki sesuai kemampuan nyata.
# Hanya class yang benar-benar bisa refund yang
# mewarisi MetodePembayaranRefundable.
# ============================================================

from abc import ABC, abstractmethod


# ── Hierarki dasar ────────────────────────────────────────────
class MetodePembayaran(ABC):
    """
    Kontrak dasar: semua metode pembayaran PASTI bisa bayar().
    Tidak menjanjikan refund — itu kontrak terpisah.
    """

    @abstractmethod
    def bayar(self, jumlah: float) -> str:
        pass

    def nama(self) -> str:
        return self.__class__.__name__

    def info(self) -> str:
        return f"[{self.nama()}]"


# ── Hierarki refundable — hanya yang benar-benar bisa ────────
class MetodePembayaranRefundable(MetodePembayaran):
    """
    Kontrak tambahan: class ini DAN semua subclass-nya
    dijamin bisa refund(). Tidak ada pengecualian.
    """

    @abstractmethod
    def refund(self, jumlah: float) -> str:
        pass


# ── Implementasi konkret ──────────────────────────────────────
class TransferBank(MetodePembayaranRefundable):
    """Transfer bank — bisa bayar dan refund."""

    def bayar(self, jumlah: float) -> str:
        return f"[Transfer] Membayar Rp{jumlah:,.0f} via rekening bank."

    def refund(self, jumlah: float) -> str:
        return f"[Transfer] Refund Rp{jumlah:,.0f} ke rekening asal (1-3 hari kerja)."


class QrisDigital(MetodePembayaranRefundable):
    """QRIS — bisa bayar dan refund."""

    def bayar(self, jumlah: float) -> str:
        return f"[QRIS] Scan & bayar Rp{jumlah:,.0f}."

    def refund(self, jumlah: float) -> str:
        return f"[QRIS] Refund Rp{jumlah:,.0f} ke dompet digital (instan)."


class KartuDebit(MetodePembayaranRefundable):
    """Kartu debit — bisa bayar dan refund."""

    def bayar(self, jumlah: float) -> str:
        return f"[Debit] Swipe kartu Rp{jumlah:,.0f}."

    def refund(self, jumlah: float) -> str:
        return f"[Debit] Refund Rp{jumlah:,.0f} ke kartu (3-5 hari kerja)."


class COD(MetodePembayaran):
    """
    COD hanya mewarisi MetodePembayaran (dasar).
    Tidak mengklaim bisa refund — jujur dengan kemampuannya.
    """

    def bayar(self, jumlah: float) -> str:
        return f"[COD] Bayar tunai Rp{jumlah:,.0f} kepada kurir saat barang tiba."

    def info_refund(self) -> str:
        return "[COD] Refund dilakukan manual via admin (hubungi CS)."


class Tunai(MetodePembayaran):
    """
    Bayar tunai di kasir — tidak bisa refund otomatis.
    Sama seperti COD, jujur tanpa klaim refund.
    """

    def bayar(self, jumlah: float) -> str:
        return f"[Tunai] Bayar Rp{jumlah:,.0f} di kasir."


# ── Fungsi-fungsi yang aman ───────────────────────────────────
def proses_bayar(metode: MetodePembayaran, jumlah: float) -> None:
    """Aman menerima SEMUA subclass MetodePembayaran."""
    print(metode.bayar(jumlah))


def proses_refund(metode: MetodePembayaranRefundable, jumlah: float) -> None:
    """
    Hanya menerima yang DIJAMIN bisa refund.
    COD dan Tunai tidak bisa masuk ke sini secara tipe.
    """
    print(metode.refund(jumlah))


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 3 — SOLID (Menerapkan LSP)")
    print("=" * 55)

    transfer = TransferBank()
    qris     = QrisDigital()
    debit    = KartuDebit()
    cod      = COD()
    tunai    = Tunai()

    print("\n--- Proses Pembayaran (semua metode) ---")
    for metode in [transfer, qris, debit, cod, tunai]:
        proses_bayar(metode, 75_000)

    print("\n--- Proses Refund (hanya yang Refundable) ---")
    for metode in [transfer, qris, debit]:   # COD & Tunai tidak masuk!
        proses_refund(metode, 75_000)

    print("\n--- COD: info refund manual ---")
    print(cod.info_refund())

    print("\n[KEUNTUNGAN LSP]")
    print("- proses_bayar() aman menerima SEMUA MetodePembayaran.")
    print("- proses_refund() dijamin tidak pernah crash.")
    print("- COD tidak bisa 'diteroboskan' ke proses_refund() secara tipe.")
    print("- Tidak ada NotImplementedError yang mengejutkan.")
    print("- Hierarki class sound dan dapat diandalkan.")
