# ============================================
#        BUBBLE SORT 
# ============================================

import time
import os
from colorama import Fore, Style, init

init(autoreset=True)

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def bubble_sort(data):
    n = len(data)
    print(Fore.CYAN + "\n🔵 Proses Bubble Sort Dimulai...")
    print("-" * 50)

    for i in range(n - 1):
        print(Fore.YELLOW + f"\n➡ PASS {i+1}")
        swapped = False

        for j in range(n - i - 1):
            print(Fore.WHITE + f"   Membandingkan {data[j]} {Fore.MAGENTA}dan{Fore.WHITE} {data[j+1]}")
            time.sleep(0.2)

            if data[j] > data[j+1]:
                print(Fore.RED + f"   🔄 Ditukar!  {data[j]} <-> {data[j+1]}")
