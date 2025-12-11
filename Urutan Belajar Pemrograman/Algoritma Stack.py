# ==========================================================
#                 PROGRAM ALGORITMA STACK
# ==========================================================

# Warna teks untuk mempercantik tampilan
class Color:
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    CYAN = "\033[96m"
    END = "\033[0m"


print(Color.HEADER + "========== PROGRAM STACK (LIFO) ==========\n" + Color.END)


# ----------------------------------------------------------
#                       CLASS STACK
# ----------------------------------------------------------
class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)
        print(Color.GREEN + f"[ PUSH ] → {item} ditambahkan ke stack" + Color.END)
        self.visual()

    def pop(self):
        if self.is_empty():
            print(Color.RED + "[ POP ] Stack kosong! Tidak dapat menghapus." + Color.END)
            return None
        removed = self.items.pop()
        print(Color.YELLOW + f"[ POP ] → {removed} dihapus dari stack" + Color.END)
        self.visual()
        return removed

    def peek(self):
        if self.is_empty():
            print(Color.RED + "[ PEEK ] Stack kosong!" + Color.END)
            return None
        print(Color.CYAN + f"[ PEEK ] Data teratas: {self.items[-1]}" + Color.END)
        return self.items[-1]

    def visual(self):
        print(Color.BLUE + "\n--- Tampilan Stack (atas ↓) ---" + Color.END)
        if self.is_empty():
            print(Color.RED + "[ KOSONG ]" + Color.END)
        else:
            for item in reversed(self.items):
                print(Color.GREEN + f"|  {item}  |" + Color.END)
                print(Color.BLUE + "------" + Color.END)
        print()  # baris kosong


# ----------------------------------------------------------
#                CONTOH PENGGUNAAN STACK
# ----------------------------------------------------------

stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

stack.peek()
stack.pop()
stack.pop()
stack.pop()
stack.pop()   # mencoba pop ketika kosong

print(Color.HEADER + "\n========== PROGRAM SELESAI ==========" + Color.END)
