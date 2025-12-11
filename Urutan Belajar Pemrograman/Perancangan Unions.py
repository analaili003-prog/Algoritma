# ==========================================================
#                PROGRAM PERANCANGAN UNION
#                 (Simulasi Union di Python)
# ==========================================================

# Warna teks agar tampilan lebih menarik
class Color:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    RED = "\033[91m"
    END = "\033[0m"

print(Color.HEADER + "========== SIMULASI UNION DATA ==========\n" + Color.END)


# ----------------------------------------------------------
#                    CLASS UNION SIMULATION
# ----------------------------------------------------------
class UnionData:
    def __init__(self):
        self.data = None    # variabel dapat menyimpan berbagai tipe

    def garis(self):
        print(Color.BLUE + "-" * 45 + Color.END)

    def set_int(self, value):
        self.data = int(value)
        print(Color.CYAN + "Mengisi data sebagai INTEGER..." + Color.END)
        print(Color.GREEN + f"Nilai saat ini : {self.data}" + Color.END)
        self.garis()

    def set_float(self, value):
        self.data = float(value)
        print(Color.CYAN + "Mengisi data sebagai FLOAT..." + Color.END)
        print(Color.GREEN + f"Nilai saat ini : {self.data}" + Color.END)
        self.garis()

    def set_string(self, value):
        self.data = str(value)
        print(Color.CYAN + "Mengisi data sebagai STRING..." + Color.END)
        print(Color.GREEN + f"Nilai saat ini : {self.data}" + Color.END)
        self.garis()


# ----------------------------------------------------------
#          PENGUJIAN UNION (SAMA SEPERTI UNION di C)
# ----------------------------------------------------------
u = UnionData()

u.set_int(25)
u.set_float(3.14)
u.set_string("Hello Union!")

print(Color.HEADER + "\n========== PROGRAM SELESAI ==========" + Color.END)
