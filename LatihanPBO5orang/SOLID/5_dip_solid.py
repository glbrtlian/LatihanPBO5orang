# ============================================================
# Program 5 — MENERAPKAN DIP (Dependency Inversion Principle)
# Konteks: Sistem Notifikasi Jadwal Kuliah (Refactor dari non_solid/5)
#
# SOLUSI: SistemNotifikasi bergantung pada abstraksi
# IPengirimPesan dan ILogger — bukan pada implementasi konkret.
# Implementasi diinjeksi dari luar (Dependency Injection).
# ============================================================

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime


# ── Abstraksi (interface) ─────────────────────────────────────
class IPengirimPesan(ABC):
    """Kontrak: semua pengirim pesan harus bisa kirim()."""

    @abstractmethod
    def kirim(self, tujuan: str, subjek: str, isi: str) -> bool:
        pass

    def nama_channel(self) -> str:
        return self.__class__.__name__


class ILogger(ABC):
    """Kontrak: semua logger harus bisa catat()."""

    @abstractmethod
    def catat(self, entri: str) -> None:
        pass


# ── Implementasi konkret: pengirim ───────────────────────────
class PengirimEmailSMTP(IPengirimPesan):
    """Pengirim via email SMTP — digunakan di production."""

    def __init__(self, host: str, port: int):
        self._host = host
        self._port = port

    def kirim(self, tujuan: str, subjek: str, isi: str) -> bool:
        # Simulasi — di production ini pakai smtplib
        print(f"[SMTP:{self._host}] → {tujuan} | {subjek}")
        return True

    def nama_channel(self) -> str:
        return "Email SMTP"


class PengirimWhatsApp(IPengirimPesan):
    """Pengirim via WhatsApp API — alternatif channel."""

    def kirim(self, tujuan: str, subjek: str, isi: str) -> bool:
        print(f"[WhatsApp] → {tujuan} | {subjek}: {isi[:40]}...")
        return True

    def nama_channel(self) -> str:
        return "WhatsApp"


class PengirimTelegram(IPengirimPesan):
    """Pengirim via Telegram Bot — untuk notif cepat."""

    def kirim(self, tujuan: str, subjek: str, isi: str) -> bool:
        print(f"[Telegram] → {tujuan} | {subjek}")
        return True

    def nama_channel(self) -> str:
        return "Telegram"


# ── Implementasi konkret: logger ─────────────────────────────
class LoggerFile(ILogger):
    """Logger ke file teks — digunakan di production."""

    def __init__(self, path: str = "notifikasi.log"):
        self._path = path

    def catat(self, entri: str) -> None:
        with open(self._path, "a") as f:
            f.write(entri + "\n")
        print(f"[LogFile] Dicatat ke {self._path}")


class LoggerKonsol(ILogger):
    """Logger ke konsol — untuk development/debug."""

    def catat(self, entri: str) -> None:
        print(f"[LogKonsol] {entri}")


@dataclass
class LoggerMock(ILogger):
    """
    Logger in-memory — untuk unit test.
    Zero side effect: tidak menyentuh file system.
    """
    log: list = field(default_factory=list)

    def catat(self, entri: str) -> None:
        self.log.append(entri)

    def tampilkan(self) -> None:
        print(f"[LogMock] {len(self.log)} entri tercatat:")
        for i, e in enumerate(self.log, 1):
            print(f"  {i}. {e}")


# ── High-level module — bergantung pada abstraksi ────────────
class SistemNotifikasi:
    """
    High-level module.
    Tidak tahu apakah pengirimnya Email, WhatsApp, atau Telegram.
    Tidak tahu apakah logger-nya file, konsol, atau mock.
    Dependency diinjeksi dari luar.
    """

    def __init__(self, pengirim: IPengirimPesan, logger: ILogger):
        self._pengirim = pengirim
        self._logger   = logger

    def kirim_notif_jadwal(self, tujuan: str, matkul: str,
                            ruangan: str, jam: str) -> bool:
        subjek = f"Jadwal Kuliah: {matkul}"
        isi = (
            f"Mata kuliah : {matkul}\n"
            f"Ruangan     : {ruangan}\n"
            f"Jam         : {jam}\n"
            f"Harap hadir tepat waktu."
        )
        ok = self._pengirim.kirim(tujuan, subjek, isi)
        ts = datetime.now().strftime("%Y-%m-%d %H:%M")
        self._logger.catat(
            f"{ts} | [{self._pengirim.nama_channel()}] "
            f"→ {tujuan} | {matkul}"
        )
        return ok

    def kirim_notif_nilai(self, tujuan: str,
                           matkul: str, nilai: str) -> bool:
        subjek = f"Nilai Keluar: {matkul}"
        isi    = f"Nilai {matkul} Anda: {nilai}"
        ok = self._pengirim.kirim(tujuan, subjek, isi)
        ts = datetime.now().strftime("%Y-%m-%d %H:%M")
        self._logger.catat(
            f"{ts} | [{self._pengirim.nama_channel()}] "
            f"Nilai {matkul}={nilai} → {tujuan}"
        )
        return ok


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 5 — SOLID (Menerapkan DIP)")
    print("=" * 55)

    # ── Scenario 1: Production — Email + File Log
    print("\n[Scenario 1] Production: Email SMTP + Logger File")
    sistem_prod = SistemNotifikasi(
        pengirim=PengirimEmailSMTP("mail.kampus.id", 587),
        logger  =LoggerKonsol()    # ganti LoggerFile() jika ada izin tulis
    )
    sistem_prod.kirim_notif_jadwal(
        tujuan  ="andi@student.kampus.id",
        matkul  ="Pemrograman Berorientasi Objek",
        ruangan ="Lab Komputer 3",
        jam     ="08.00 - 10.30"
    )
    sistem_prod.kirim_notif_nilai(
        tujuan ="andi@student.kampus.id",
        matkul ="OOP",
        nilai  ="A"
    )

    # ── Scenario 2: Ganti channel ke WhatsApp — tanpa ubah SistemNotifikasi!
    print("\n[Scenario 2] Ganti ke WhatsApp — SistemNotifikasi tidak diubah!")
    sistem_wa = SistemNotifikasi(
        pengirim=PengirimWhatsApp(),
        logger  =LoggerKonsol()
    )
    sistem_wa.kirim_notif_jadwal(
        tujuan  ="08123456789",
        matkul  ="Basis Data",
        ruangan ="Gedung A-201",
        jam     ="13.00 - 15.30"
    )

    # ── Scenario 3: Unit test — Mock, zero side effect!
    print("\n[Scenario 3] Unit Test: Mock pengirim + LoggerMock")

    class PengirimMock(IPengirimPesan):
        def __init__(self): self.terkirim = []
        def kirim(self, tujuan, subjek, isi):
            self.terkirim.append({"tujuan": tujuan, "subjek": subjek})
            return True
        def nama_channel(self): return "Mock"

    mock_pengirim = PengirimMock()
    mock_logger   = LoggerMock()
    sistem_test   = SistemNotifikasi(mock_pengirim, mock_logger)

    sistem_test.kirim_notif_jadwal("budi@student.id", "Kalkulus", "B-101", "10.00")
    sistem_test.kirim_notif_nilai("budi@student.id", "Kalkulus", "B+")

    print(f"\n  Assert: 2 pesan terkirim → {len(mock_pengirim.terkirim) == 2}")
    mock_logger.tampilkan()

    print("\n[KEUNTUNGAN DIP]")
    print("- Ganti channel: hanya ganti argumen konstruktor.")
    print("- Ganti logger  : hanya ganti argumen konstruktor.")
    print("- Unit test     : inject Mock — zero SMTP, zero file.")
    print("- SistemNotifikasi tidak pernah perlu dibuka lagi.")
