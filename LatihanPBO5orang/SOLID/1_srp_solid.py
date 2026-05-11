# ============================================================
# Program 1 — MENERAPKAN SRP (Single Responsibility Principle)
# Konteks: Sistem Perpustakaan (Refactor dari non_solid/1)
#
# SOLUSI: Setiap class punya tepat satu tanggung jawab
# dan satu alasan untuk berubah.
# ============================================================

from dataclasses import dataclass


# ── 1. Data class — hanya menyimpan data buku ────────────────
@dataclass
class Buku:
    """Tanggung jawab: representasi data buku saja."""
    isbn      : str
    judul     : str
    pengarang : str
    stok      : int


# ── 2. Validasi — hanya logika validasi ──────────────────────
class ValidasiBuku:
    """Tanggung jawab: memastikan data buku valid."""

    @staticmethod
    def periksa(buku: Buku) -> None:
        if len(buku.isbn) != 13:
            raise ValueError(
                f"ISBN harus 13 digit, dapat: {len(buku.isbn)}"
            )
        if buku.stok < 0:
            raise ValueError("Stok tidak boleh negatif.")
        print(f"[Validasi OK] '{buku.judul}' lolos validasi.")

    @staticmethod
    def isbn_valid(isbn: str) -> bool:
        return len(isbn) == 13 and isbn.isdigit()


# ── 3. Format tampilan — hanya format label ──────────────────
class LabelBuku:
    """Tanggung jawab: mengformat buku untuk ditampilkan."""

    @staticmethod
    def format_singkat(buku: Buku) -> str:
        return f"[{buku.isbn}] {buku.judul}"

    @staticmethod
    def format_lengkap(buku: Buku) -> str:
        status = "Tersedia" if buku.stok > 0 else "HABIS"
        return (
            f"ISBN      : {buku.isbn}\n"
            f"Judul     : {buku.judul}\n"
            f"Pengarang : {buku.pengarang}\n"
            f"Stok      : {buku.stok} ({status})"
        )


# ── 4. Repositori — hanya persistensi data ───────────────────
class RepoBuku:
    """Tanggung jawab: menyimpan dan mengambil data buku."""

    def __init__(self):
        self._data: dict[str, Buku] = {}   # simulasi DB in-memory

    def simpan(self, buku: Buku) -> None:
        self._data[buku.isbn] = buku
        print(f"[Repo] '{buku.judul}' disimpan (ISBN: {buku.isbn}).")

    def ambil(self, isbn: str) -> Buku | None:
        return self._data.get(isbn)

    def semua(self) -> list[Buku]:
        return list(self._data.values())


# ── 5. Notifikasi — hanya pengiriman alert ───────────────────
class NotifikasiStok:
    """Tanggung jawab: mengirim notifikasi stok rendah."""

    def __init__(self, pengirim_email):
        self._pengirim = pengirim_email

    def cek_dan_kirim(self, buku: Buku) -> None:
        if buku.stok == 0:
            self._pengirim.kirim(
                "admin@perpus.id",
                f"STOK HABIS: '{buku.judul}' — segera tambah stok!"
            )


# ── Simulasi PengirimEmail ────────────────────────────────────
class PengirimEmailDummy:
    """Simulasi pengirim email untuk demo."""
    def kirim(self, tujuan: str, pesan: str) -> None:
        print(f"[Email] → {tujuan} | {pesan}")


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 1 — SOLID (Menerapkan SRP)")
    print("=" * 55)

    buku1 = Buku("9786020651234", "Laskar Pelangi",  "Andrea Hirata", 5)
    buku2 = Buku("9786020651235", "Bumi Manusia",    "Pramoedya A.",  0)

    validator = ValidasiBuku()
    repo      = RepoBuku()
    notif     = NotifikasiStok(PengirimEmailDummy())

    print("\n--- Validasi ---")
    validator.periksa(buku1)
    validator.periksa(buku2)

    print("\n--- Simpan ke Repo ---")
    repo.simpan(buku1)
    repo.simpan(buku2)

    print("\n--- Format Label ---")
    for b in repo.semua():
        print(LabelBuku.format_lengkap(b))
        print()

    print("--- Cek Notifikasi Stok ---")
    for b in repo.semua():
        notif.cek_dan_kirim(b)

    print("\n[KEUNTUNGAN SRP]")
    print("- Test ValidasiBuku: tidak butuh DB atau SMTP.")
    print("- Ganti logika email: hanya buka NotifikasiStok.")
    print("- Ganti struktur DB: hanya buka RepoBuku.")
    print("- Setiap class punya tepat 1 alasan untuk berubah.")
