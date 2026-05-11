# ============================================================
# Program 4 — MENERAPKAN ISP (Interface Segregation Principle)
# Konteks: Sistem Laporan Akademik (Refactor dari non_solid/4)
#
# SOLUSI: Interface besar dipecah menjadi interface kecil
# dan terfokus. Setiap class hanya implement yang relevan.
# ============================================================

from abc import ABC, abstractmethod


# ── Interface kecil dan terfokus ─────────────────────────────
class BisaCSV(ABC):
    """Kontrak: class ini bisa mengekspor ke CSV."""
    @abstractmethod
    def ke_csv(self) -> str:
        pass


class BisaPDF(ABC):
    """Kontrak: class ini bisa mengekspor ke PDF."""
    @abstractmethod
    def ke_pdf(self) -> bytes:
        pass


class BisaExcel(ABC):
    """Kontrak: class ini bisa mengekspor ke Excel."""
    @abstractmethod
    def ke_excel(self) -> bytes:
        pass


class BisaGrafik(ABC):
    """Kontrak: class ini bisa menghasilkan data grafik."""
    @abstractmethod
    def ke_grafik(self) -> dict:
        pass


class BisaEmail(ABC):
    """Kontrak: class ini bisa mengirim laporan via email."""
    @abstractmethod
    def kirim_email(self, tujuan: str) -> bool:
        pass


# ── Implementasi: hanya implement yang relevan ────────────────
class LaporanNilaiMahasiswa(BisaCSV, BisaPDF, BisaExcel,
                             BisaGrafik, BisaEmail):
    """
    Laporan nilai — membutuhkan semua format.
    Implement semua interface karena memang relevan.
    """

    def ke_csv(self) -> str:
        return "nim,nama,matkul,nilai\n2301001,Andi,OOP,A\n2301002,Budi,OOP,B\n"

    def ke_pdf(self) -> bytes:
        return b"%PDF-1.4 ... (rekap nilai mahasiswa)"

    def ke_excel(self) -> bytes:
        return b"PK... (Excel rekap nilai mahasiswa)"

    def ke_grafik(self) -> dict:
        return {
            "judul" : "Distribusi Nilai OOP",
            "labels": ["A", "B", "C", "D"],
            "data"  : [15, 22, 8, 3]
        }

    def kirim_email(self, tujuan: str) -> bool:
        print(f"[Email] Laporan nilai dikirim ke {tujuan}")
        return True


class LaporanAbsensiHarian(BisaCSV):
    """
    Laporan absensi — hanya butuh CSV.
    Tidak implement PDF/Excel/Grafik/Email karena tidak relevan.
    Zero method palsu.
    """

    def ke_csv(self) -> str:
        return (
            "nim,nama,tanggal,status\n"
            "2301001,Andi,2025-05-10,HADIR\n"
            "2301002,Budi,2025-05-10,IZIN\n"
        )


class LaporanKeuanganProdi(BisaPDF, BisaEmail):
    """
    Laporan keuangan — hanya butuh PDF dan email ke dekan.
    Tidak implement CSV/Excel/Grafik karena tidak relevan.
    """

    def ke_pdf(self) -> bytes:
        return b"%PDF-1.4 ... (laporan keuangan prodi)"

    def kirim_email(self, tujuan: str) -> bool:
        print(f"[Email] Laporan keuangan dikirim ke {tujuan}")
        return True


class LaporanPrestasiMahasiswa(BisaPDF, BisaGrafik, BisaEmail):
    """
    Laporan prestasi — butuh PDF, grafik visualisasi, dan email.
    Tidak butuh CSV atau Excel.
    """

    def ke_pdf(self) -> bytes:
        return b"%PDF-1.4 ... (laporan prestasi mahasiswa)"

    def ke_grafik(self) -> dict:
        return {
            "judul" : "IPK vs Prestasi Ekstrakurikuler",
            "labels": ["Q1", "Q2", "Q3", "Q4"],
            "data"  : [3.2, 3.5, 3.7, 3.9]
        }

    def kirim_email(self, tujuan: str) -> bool:
        print(f"[Email] Laporan prestasi dikirim ke {tujuan}")
        return True


# ── Fungsi yang memanfaatkan interface terfokus ───────────────
def ekspor_ke_csv(laporan: BisaCSV) -> None:
    """Hanya menerima laporan yang memang bisa CSV."""
    data = laporan.ke_csv()
    baris = data.strip().split("\n")
    print(f"  Header: {baris[0]}")
    print(f"  Data  : {len(baris)-1} baris")


def tampilkan_grafik(laporan: BisaGrafik) -> None:
    """Hanya menerima laporan yang memang bisa grafik."""
    g = laporan.ke_grafik()
    print(f"  Grafik : {g['judul']}")
    print(f"  Labels : {g['labels']}")
    print(f"  Data   : {g['data']}")


def kirim_ke_pimpinan(laporan: BisaEmail, email: str) -> None:
    """Hanya menerima laporan yang bisa dikirim email."""
    laporan.kirim_email(email)


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 4 — SOLID (Menerapkan ISP)")
    print("=" * 55)

    nilai    = LaporanNilaiMahasiswa()
    absensi  = LaporanAbsensiHarian()
    keuangan = LaporanKeuanganProdi()
    prestasi = LaporanPrestasiMahasiswa()

    print("\n--- Ekspor CSV ---")
    for lap in [nilai, absensi]:       # keuangan tidak bisa CSV
        print(f"\n  {lap.__class__.__name__}:")
        ekspor_ke_csv(lap)

    print("\n--- Tampilkan Grafik ---")
    for lap in [nilai, prestasi]:      # absensi & keuangan tidak bisa grafik
        print(f"\n  {lap.__class__.__name__}:")
        tampilkan_grafik(lap)

    print("\n--- Kirim Email ke Pimpinan ---")
    for lap, email in [
        (nilai,    "wadir@kampus.id"),
        (keuangan, "dekan@kampus.id"),
        (prestasi, "rektor@kampus.id"),
    ]:
        print(f"  {lap.__class__.__name__}: ", end="")
        kirim_ke_pimpinan(lap, email)

    print("\n[KEUNTUNGAN ISP]")
    print("- LaporanAbsensi hanya implement BisaCSV — zero method palsu.")
    print("- LaporanKeuangan hanya PDF & Email — tidak ada NotImplementedError.")
    print("- Type checker/IDE langsung merah jika salah gunakan.")
    print("- Interface = kontrak yang jujur, bukan formalitas kosong.")
