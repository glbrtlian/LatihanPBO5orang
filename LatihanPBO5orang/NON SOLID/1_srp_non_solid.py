# ============================================================
# Program 1 — MELANGGAR SRP (Single Responsibility Principle)
# Konteks: Sistem Perpustakaan
#
# MASALAH: Class Buku mengurus data, validasi, format tampilan,
# database, DAN notifikasi email sekaligus.
# Setiap perubahan pada logika email/DB/format
# memaksa kita membuka class Buku lagi.
# ============================================================

import smtplib
import sqlite3


class Buku:
    def __init__(self, isbn: str, judul: str, pengarang: str, stok: int):
        self.isbn      = isbn
        self.judul     = judul
        self.pengarang = pengarang
        self.stok      = stok

    # Tanggung jawab 1 — validasi bisnis
    def validasi(self):
        if len(self.isbn) != 13:
            raise ValueError(f"ISBN harus 13 digit, dapat: {len(self.isbn)}")
        if self.stok < 0:
            raise ValueError("Stok tidak boleh negatif")
        print(f"[Validasi OK] {self.judul}")

    # Tanggung jawab 2 — format tampilan
    def format_label(self) -> str:
        return f"[{self.isbn}] {self.judul} — {self.pengarang} (Stok: {self.stok})"

    # Tanggung jawab 3 — simpan ke database
    def simpan_ke_db(self, db_path: str = "perpustakaan.db"):
        conn = sqlite3.connect(db_path)
        conn.execute(
            "CREATE TABLE IF NOT EXISTS buku "
            "(isbn TEXT, judul TEXT, pengarang TEXT, stok INTEGER)"
        )
        conn.execute(
            "INSERT INTO buku VALUES (?, ?, ?, ?)",
            (self.isbn, self.judul, self.pengarang, self.stok)
        )
        conn.commit()
        conn.close()
        print(f"[DB] Buku '{self.judul}' disimpan.")

    # Tanggung jawab 4 — notifikasi email
    def kirim_notif_stok_habis(self, smtp_host: str, smtp_port: int):
        if self.stok == 0:
            try:
                server = smtplib.SMTP(smtp_host, smtp_port)
                server.sendmail(
                    "sistem@perpus.id",
                    "admin@perpus.id",
                    f"Subject: Stok Habis\n\nBuku '{self.judul}' stok habis!"
                )
                server.quit()
                print(f"[Email] Notifikasi stok habis terkirim untuk '{self.judul}'")
            except Exception as e:
                print(f"[Email ERROR] {e}")


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 1 — NON SOLID (Melanggar SRP)")
    print("=" * 55)

    buku = Buku("9786020651234", "Laskar Pelangi", "Andrea Hirata", 0)

    buku.validasi()
    print(buku.format_label())

    # buku.simpan_ke_db()          # butuh SQLite
    # buku.kirim_notif_stok_habis(...)  # butuh SMTP server

    print("\n[MASALAH]")
    print("- Test validasi ISBN pun butuh setup DB & SMTP.")
    print("- Ubah format email → buka class Buku yang sudah tested.")
    print("- Ubah struktur DB → buka class Buku yang sama.")
    print("- 1 class punya 4 alasan berbeda untuk berubah.")
