# ==========================================================
#            PROGRAM PERANCANGAN STRUKTUR (CLASS)
# ==========================================================

# Warna teks untuk tampilan lebih menarik
class Color:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    END = "\033[0m"

print(Color.HEADER + "===== DATA MAHASISWA SISTEM INFORMASI =====\n" + Color.END)

# ----------------------------------------------------------
#            STRUCTURE (CLASS) MAHASISWA
# ----------------------------------------------------------
class Mahasiswa:
    def __init__(self, nama, nim, jurusan):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

    def tampilkan(self, nomor):
        print(Color.CYAN + f"Data Mahasiswa #{nomor}" + Color.END)
        print(Color.GREEN + f"Nama     : {self.nama}" + Color.END)
        print(Color.GREEN + f"NIM      : {self.nim}" + Color.END)
        print(Color.GREEN + f"Jurusan  : {self.jurusan}" + Color.END)
        print(Color.BLUE + "-" * 40 + Color.END)


# ----------------------------------------------------------
#            MEMBUAT OBJEK STRUKTUR
# ----------------------------------------------------------
mhs1 = Mahasiswa("Ana Laili", "2024555", "Sistem Informasi")
mhs2 = Mahasiswa("Rina", "2024666", "Informatika")

# Tampilkan dengan nomor urut
mhs1.tampilkan(1)
mhs2.tampilkan(2)

print(Color.HEADER + "\n===== DATA BERHASIL DITAMPILKAN =====" + Color.END)
