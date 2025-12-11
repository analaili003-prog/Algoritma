import time
import os
import random

# Fungsi untuk menampilkan array sebagai "bar"
def show_bars(arr, highlight=None):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("🔥 QUICK SORT ANIMASI 🔥\n")

    for i, val in enumerate(arr):
        bar = "█" * val
        if highlight is not None and i == highlight:
            print(f"👉 [{val:2}] {bar}")   # menunjuk elemen yang sedang diproses
        else:
            print(f"    [{val:2}] {bar}")
    time.sleep(0.4)


def quick_sort_visual(arr):
    # Panggil quick sort dengan visual
    def quick_sort(arr, left, right):
        if left < right:
            pivot_index = partition(arr, left, right)
            quick_sort(arr, left, pivot_index - 1)
            quick_sort(arr, pivot_index + 1, right)

    # Fungsi partisi
    def partition(arr, left, right):
        pivot = arr[right]
        show_bars(arr, right)
        print(f"\n🎯 Pivot: {pivot}\n")
        time.sleep(0.5)

        i = left - 1
        for j in range(left, right):
            show_bars(arr, j)
            print(f"\n🔎 Membandingkan: {arr[j]} dengan pivot {pivot}")
            time.sleep(0.4)

            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                show_bars(arr, i)
                print(f"\n🔄 Swap {arr[i]} dengan {arr[j]}")
                time.sleep(0.4)

        arr[i + 1], arr[right] = arr[right], arr[i + 1]
        show_bars(arr, i + 1)
        print(f"\n✅ Pivot dipindahkan ke posisi benar!")
        time.sleep(0.5)
        return i + 1

    quick_sort(arr, 0, len(arr) - 1)


# ===== PROGRAM UTAMA =====
data = random.sample(range(3, 20), 10)  # angka acak biar bar terlihat
print("Data awal:", data)
time.sleep(1)

quick_sort_visual(data)

print("\n Hasil Akhir (Sudah Terurut):", data)
