# ============================================================
# Program 5 — MELANGGAR DIP (Dependency Inversion Principle)
# Konteks: Sistem Notifikasi Jadwal Kuliah
#
# MASALAH: SistemNotifikasi hardcode langsung ke EmailSMTP
# dan penulisan log ke file. Tidak bisa diganti tanpa
# membuka class ini. Unit test butuh SMTP server nyata.
# ============================================================

import smtplib
import datetime


class SistemNotifikasi:
    def __init__(self):
        # HARDCODED — tidak bisa diganti tanpa ubah class ini!
        self.smtp_host  = "mail.kampus.id"
        self.smtp_port  = 587
        self.log_path   = "notifikasi.log"
        self.pengirim   = "sistem@kampus.id"

    def kirim_notif_jadwal(self, mahasiswa_email: str,
                           matkul: str, ruangan: str,
                           jam: str) -> bool:
        pesan = (
            f"Subject: Jadwal Kuliah\n\n"
            f"Yth. Mahasiswa,\n\n"
            f"Mata kuliah : {matkul}\n"
            f"Ruangan     : {ruangan}\n"
            f"Jam         : {jam}\n\n"
            f"Harap hadir tepat waktu."
        )

        # Langsung pakai SMTP konkret — tidak bisa di-mock!
        try:
            server = smtplib.SMTP(self.smtp_host, self.smtp_port)
            server.sendmail(self.pengirim, mahasiswa_email, pesan)
            server.quit()
            print(f"[Email] Terkirim ke {mahasiswa_email}")
        except Exception as e:
            print(f"[Email ERROR] {e}")
            return False

        # Langsung tulis ke file konkret — tidak bisa di-mock!
        try:
            with open(self.log_path, "a") as f:
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
                f.write(f"{timestamp} | {mahasiswa_email} | {matkul}\n")
            print(f"[Log] Dicatat ke {self.log_path}")
        except Exception as e:
            print(f"[Log ERROR] {e}")

        return True

    def kirim_notif_nilai(self, mahasiswa_email: str,
                          matkul: str, nilai: str) -> bool:
        pesan = (
            f"Subject: Nilai Keluar\n\n"
            f"Nilai {matkul} Anda: {nilai}"
        )
        try:
            server = smtplib.SMTP(self.smtp_host, self.smtp_port)
            server.sendmail(self.pengirim, mahasiswa_email, pesan)
            server.quit()
            return True
        except Exception as e:
            print(f"[Email ERROR] {e}")
            return False


# ─── Demo ────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  PROGRAM 5 — NON SOLID (Melanggar DIP)")
    print("=" * 55)

    sistem = SistemNotifikasi()

    print("\n[Mencoba kirim notifikasi jadwal...]")
    print("(Akan gagal karena tidak ada SMTP server nyata)\n")
    sistem.kirim_notif_jadwal(
        mahasiswa_email="andi@student.kampus.id",
        matkul="Pemrograman Berorientasi Objek",
        ruangan="Lab Komputer 3",
        jam="08.00 - 10.30"
    )

    print("\n[MASALAH]")
    print("- Unit test butuh SMTP server sungguhan.")
    print("- Unit test butuh izin tulis ke file system.")
    print("- Ganti ke WhatsApp/Telegram → harus buka SistemNotifikasi.")
    print("- Ganti log ke database → harus buka SistemNotifikasi.")
    print("- Tidak ada cara inject mock untuk testing.")
