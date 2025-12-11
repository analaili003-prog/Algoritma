import time
import os

# Warna ANSI
MERAH = "\033[91m"
HIJAU = "\033[92m"
KUNING = "\033[93m"
BIRU = "\033[94m"
CYAN = "\033[96m"
RESET = "\033[0m"

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def tampil_data(data, highlight1=None, highlight2=None):
    """Menampilkan data dengan highlight untuk elemen yang diproses"""
    tampil = ""
    for i, val in enumerate(data):
        if i == highlight1:
            tampil += f"{MERAH}[{val}]{RESET} "
        elif i == highlight2:
            tampil += f"{KUNING}({val}){RESET} "
        else:
            tampil += f"{val} "
    print(" ", tampil)


def selection_sort(data):
    n = len(data)
    print(CYAN + "=== PROSES SELECTION SORT DIMULAI ===\n" + RESET)

    for i in range(n):
        min_index = i
        print(BIRU + f"\nPASS {i+1}: Mencari nilai terkecil mulai indeks {i}" + RESET)
        time.sleep(1)

        for j in range(i + 1, n):
            clear()
            print(BIRU + f"PASS {i+1}" + RESET)
            print(f"Membandingkan {KUNING}{data[j]}{RESET} dengan {MERAH}{data[min_index]}{RESET}")
            tampil_data(data, min_index, j)
            time.sleep(0.8)

            if data[j] < data[min_index]:
                min_index = j
                print(HIJAU + f"→ Nilai terkecil diperbarui: {data[min_index]} di indeks {min_index}" + RESET)
                time.sleep(1)

        # Proses pertukaran
        clear()
        print(BIRU + f"PASS {i+1} – Pertukaran" + RESET)
        print(f"Menukar {MERAH}{data[i]}{RESET} dengan {HIJAU}{data[min_index]}{RESET}")
        tampil_data(data, i, min_index)
        time.sleep(1)

        data[i], data[min_index] = data[min_index], data[i]

        print(HIJAU + "Hasil sementara:" + RESET)
        tampil_data(data)
        time.sleep(1)

    print(CYAN + "\n=== PROSES SELESAI ===" + RESET)
    return data


# ============================
#        PROGRAM UTAMA
# ============================

clear()
data = list(map(int, input("Masukkan angka (pisahkan dengan spasi): ").split()))

print("\nData sebelum diurutkan:", data)
input("\nTekan ENTER untuk mulai sorting...")

hasil = selection_sort(data)

print("\nHasil akhir setelah diurutkan:", HIJAU, hasil, RESET)
