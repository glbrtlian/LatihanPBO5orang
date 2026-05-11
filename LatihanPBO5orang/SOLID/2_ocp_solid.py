# ============================================================
# Program 2 — MENERAPKAN OCP (Open/Closed Principle)
# Konteks: Sistem Absensi Kampus (Refactor dari non_solid/2)
#
# SOLUSI: Setiap aturan denda menjadi subclass tersendiri.
# KalkulatorDenda tidak perlu dimodifikasi sama sekali
# saat ada tipe baru.
# ============================================================

from abc import ABC, abstractmethod


# ── Abstraksi ─────────────────────────────────────────────────
class AturanDenda(ABC):
    """
    Interface untuk semua aturan denda.
    Open for extension — tambah tipe baru = subclass baru.
    Closed for modification — KalkulatorDenda tidak berubah.
    """

    @abstractmethod
    def hitung(self, menit_terlambat: int) -> int:
        """Kembalikan jumlah denda dalam rupiah. -1 = tidak hadir."""
        pass

    @abstractmethod
    def label(self) -> str:
        """Nama tipe pengguna."""
        pass

    def keterangan(self, menit: int) -> str:
        denda = self.hitung(menit)
        if denda == -1:
            return "Tidak hadir (melewati batas toleransi)"
        return f"Denda: Rp{denda:,}"


# ── Implementasi konkret ──────────────────────────────────────
class DendaMahasiswa(AturanDenda):
    """Mahasiswa: toleransi 15 menit, Rp500/menit."""
    TOLERANSI = 15
    TARIF     = 500

    def hitung(self, menit: int) -> int:
        if menit > self.TOLERANSI:
            return -1        # dianggap tidak hadir
        return menit * self.TARIF

    def label(self) -> str:
        return "Mahasiswa"


class DendaDosen(AturanDenda):
    """Dosen: tidak ada toleransi, Rp2.000/menit."""
    TARIF = 2_000

    def hitung(self, menit: int) -> int:
        return menit * self.TARIF

    def label(self) -> str:
        return "Dosen"


class DendaStaff(AturanDenda):
    """Staff: toleransi 10 menit, Rp1.000/menit setelahnya."""
    TOLERANSI = 10
    TARIF     = 1_000

    def hitung(self, menit: int) -> int:
        if menit <= self.TOLERANSI:
            return 0
        return (menit - self.TOLERANSI) * self.TARIF

    def label(self) -> str:
        return "Staff"


class DendaAsistenDosen(AturanDenda):
    """Asisten dosen: Rp750/menit."""
    TARIF = 750

    def hitung(self, menit: int) -> int:
        return menit * self.TARIF

    def label(self) -> str:
        return "Asisten Dosen"


# Tipe BARU ditambahkan tanpa sentuh KalkulatorDenda sama sekali!
class DendaGuruBesar(AturanDenda):
    """Guru Besar: Rp5.000/menit (standar kehormatan)."""
    TARIF = 5_000

    def hitung(self, menit: int) -> int:
        return menit * self.TARIF

    def label(self) -> str:
        return "Guru Besar"


# ── Kalkulator — tidak pernah diubah lagi ────────────────────
class KalkulatorDenda:
    """
    Closed for modification.
    Tidak ada if-elif di sini — tidak akan pernah ada.
    """

    def __init__(self, aturan: AturanDenda):
        self._aturan = aturan

    def hitung(self, menit: int) -> int:
        return self._aturan.hitung(menit)

    def ringkasan(self, nama: str, menit: int) -> str:
        return (
            f"  {nama:22s} | {self._aturan.label():14s} "
            f"| {menit:3d} mnt | {self._aturan.keterangan(menit)}"
        )


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 2 — SOLID (Menerapkan OCP)")
    print("=" * 55)

    peserta = [
        ("Andi Pratama",       8,  DendaMahasiswa()),
        ("Budi Nugroho",      20,  DendaMahasiswa()),   # > 15 menit
        ("Dr. Citra",          5,  DendaDosen()),
        ("Dian (Staff)",      12,  DendaStaff()),
        ("Eko (Asisten)",      3,  DendaAsistenDosen()),
        ("Prof. Fauzi",        7,  DendaGuruBesar()),   # tipe baru!
    ]

    print(f"\n  {'Nama':22s} | {'Tipe':14s} | Mnt | Hasil")
    print("  " + "-" * 75)

    for nama, menit, aturan in peserta:
        kalk = KalkulatorDenda(aturan)
        print(kalk.ringkasan(nama, menit))

    print("\n[KEUNTUNGAN OCP]")
    print("- Tambah DendaGuruBesar: KalkulatorDenda tidak disentuh.")
    print("- Tidak ada magic string — type-safe via subclass.")
    print("- Setiap aturan bisa ditest independen.")
    print("- Kode lama tetap stabil saat fitur baru ditambahkan.")
