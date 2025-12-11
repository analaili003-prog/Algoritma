import time
import os

# ==========================
# WARNA ANSI UNTUK ANIMASI
# ==========================
MERAH = "\033[91m"
HIJAU = "\033[92m"
KUNING = "\033[93m"
BIRU = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def tampil(data, left=None, right=None):
    """Menampilkan list dengan highlight kiri dan kanan"""
    out = ""
    for i, val in enumerate(data):
        if left and i in left:
            out += f"{MERAH}[{val}]{RESET} "
        elif right and i in right:
            out += f"{HIJAU}({val}){RESET} "
        else:
            out += f"{val} "
    print(" ", out)


# ==========================
#        MERGE SORT
# ==========================
def merge_sort(data, level=0):
    indent = "   " * level  # indentasi animasi

    if len(data) > 1:
        mid = len(data) // 2
        left = data[:mid]
        right = data[mid:]

        clear()
        print(CYAN + indent + f"MEMBAGI: {data}" + RESET)
        print(indent + "KIRI :", left)
        print(indent + "KANAN:", right)
        time.sleep(1)

        # Rekursif ke bagian kiri & kanan
        merge_sort(left, level + 1)
        merge_sort(right, level + 1)

        i = j = k = 0

        clear()
        print(BIRU + indent + f"MENGGABUNGKAN {left} + {right}" + RESET)
        tampil(data)
        time.sleep(1)

        # Proses merge
        while i < len(left) and j < len(right):
            clear()
            print(BIRU + indent + "Membandingkan elemen..." + RESET)
            print(indent + f"Kiri  : {left[i] if i < len(left) else '-'}")
