# ============================================================
# Program 4 — MELANGGAR ISP (Interface Segregation Principle)
# Konteks: Sistem Laporan Akademik
#
# MASALAH: Semua generator laporan dipaksa implement
# semua method (PDF, Excel, CSV, Grafik, Email),
# termasuk yang sama sekali tidak relevan.
# ============================================================


class GeneratorLaporan:
    """
    Interface raksasa — semua class wajib implement ini.
    Tidak peduli apakah method itu relevan atau tidak.
    """

    def ke_pdf(self) -> bytes:
        raise NotImplementedError

    def ke_excel(self) -> bytes:
        raise NotImplementedError

    def ke_csv(self) -> str:
        raise NotImplementedError

    def ke_grafik(self) -> dict:
        raise NotImplementedError

    def kirim_email(self, tujuan: str) -> bool:
        raise NotImplementedError


class LaporanNilaiMahasiswa(GeneratorLaporan):
    """Laporan lengkap — semua format memang dibutuhkan."""

    def ke_pdf(self) -> bytes:
        return b"%PDF-1.4 ... (data nilai mahasiswa)"

    def ke_excel(self) -> bytes:
        return b"PK... (Excel nilai mahasiswa)"

    def ke_csv(self) -> str:
        return "nim,nama,matkul,nilai\n2301001,Andi,OOP,A\n"

    def ke_grafik(self) -> dict:
        return {"labels": ["A", "B", "C"], "data": [12, 8, 3]}

    def kirim_email(self, tujuan: str) -> bool:
        print(f"[Email] Laporan nilai dikirim ke {tujuan}")
        return True


class LaporanAbsensiHarian(GeneratorLaporan):
    """Absensi hanya butuh CSV — DIPAKSA implement 4 method lain!"""

    def ke_csv(self) -> str:
        return "nim,nama,tanggal,status\n2301001,Andi,2025-05-10,HADIR\n"

    # Dipaksa implement, padahal tidak relevan sama sekali:
    def ke_pdf(self) -> bytes:
        raise NotImplementedError("Laporan absensi tidak butuh PDF!")

    def ke_excel(self) -> bytes:
        raise NotImplementedError("Laporan absensi tidak butuh Excel!")

    def ke_grafik(self) -> dict:
        raise NotImplementedError("Laporan absensi tidak butuh grafik!")

    def kirim_email(self, tujuan: str) -> bool:
        raise NotImplementedError("Laporan absensi tidak dikirim email!")


class LaporanKeuanganProdi(GeneratorLaporan):
    """Keuangan hanya butuh PDF & email — dipaksa 3 method lain!"""

    def ke_pdf(self) -> bytes:
        return b"%PDF-1.4 ... (data keuangan prodi)"

    def kirim_email(self, tujuan: str) -> bool:
        print(f"[Email] Laporan keuangan dikirim ke {tujuan}")
        return True

    def ke_excel(self) -> bytes:
        raise NotImplementedError("Keuangan tidak pakai Excel!")

    def ke_csv(self) -> str:
        raise NotImplementedError("Keuangan tidak pakai CSV!")

    def ke_grafik(self) -> dict:
        raise NotImplementedError("Keuangan tidak pakai grafik!")


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 4 — NON SOLID (Melanggar ISP)")
    print("=" * 55)

    laporan_nilai  = LaporanNilaiMahasiswa()
    laporan_absen  = LaporanAbsensiHarian()
    laporan_keu    = LaporanKeuanganProdi()

    print("\n--- LaporanNilaiMahasiswa (semua OK) ---")
    print("  CSV   :", laporan_nilai.ke_csv().split("\n")[0])
    print("  PDF   :", laporan_nilai.ke_pdf()[:20])
    laporan_nilai.kirim_email("dekan@kampus.id")

    print("\n--- LaporanAbsensiHarian ---")
    print("  CSV   :", laporan_absen.ke_csv().split("\n")[0])
    try:
        laporan_absen.ke_pdf()
    except NotImplementedError as e:
        print(f"  ke_pdf()  → NotImplementedError: {e}")
    try:
        laporan_absen.ke_grafik()
    except NotImplementedError as e:
        print(f"  ke_grafik() → NotImplementedError: {e}")

    print("\n[MASALAH]")
    print("- LaporanAbsensi punya 4 method palsu (selalu crash).")
    print("- Caller tidak tahu method mana yang aman dipanggil.")
    print("- Setiap class baru harus define method yang tidak relevan.")
