# ============================================================
# Program 2 — MELANGGAR OCP (Open/Closed Principle)
# Konteks: Sistem Absensi Kampus
#
# MASALAH: Setiap aturan denda terlambat baru memaksa
# membuka dan memodifikasi method hitung_denda() yang
# sudah berjalan di production.
# ============================================================


class KalkulatorDenda:
    def hitung_denda(self, menit_terlambat: int, tipe: str) -> int:
        """
        Setiap tipe baru = buka & ubah method ini!
        Kode yang sudah di-test jadi 'kotor' kembali.
        """
        if tipe == "mahasiswa":
            if menit_terlambat > 15:
                return -1       # dianggap tidak hadir
            return menit_terlambat * 500

        elif tipe == "dosen":
            return menit_terlambat * 2_000

        elif tipe == "staff":
            toleransi = 10
            if menit_terlambat <= toleransi:
                return 0
            return (menit_terlambat - toleransi) * 1_000

        elif tipe == "asisten_dosen":
            return menit_terlambat * 750

        # Saat kampus tambah tipe "guru_besar" →
        # kita WAJIB buka method ini dan tambah elif lagi!
        else:
            raise ValueError(f"Tipe tidak dikenal: '{tipe}'")

    def cetak_ringkasan(self, nama: str, menit: int, tipe: str):
        denda = self.hitung_denda(menit, tipe)
        if denda == -1:
            status = "TIDAK HADIR (terlalu terlambat)"
        else:
            status = f"Denda: Rp{denda:,}"
        print(f"  {nama:20s} | {tipe:16s} | {menit:3d} menit | {status}")


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 2 — NON SOLID (Melanggar OCP)")
    print("=" * 55)

    kalk = KalkulatorDenda()

    data = [
        ("Andi Pratama",     8, "mahasiswa"),
        ("Dr. Budi",         5, "dosen"),
        ("Citra (Staff)",   12, "staff"),
        ("Dian (Asisten)",   3, "asisten_dosen"),
    ]

    print(f"\n  {'Nama':20s} | {'Tipe':16s} | {'Mnt':3s} | Hasil")
    print("  " + "-" * 68)
    for nama, menit, tipe in data:
        kalk.cetak_ringkasan(nama, menit, tipe)

    print("\n[MASALAH]")
    print("- Tambah tipe 'guru_besar' → WAJIB buka hitung_denda().")
    print("- Magic string 'mahasiswa', 'dosen' rawan typo.")
    print("- Setiap perubahan berisiko merusak tipe yang sudah ada.")
