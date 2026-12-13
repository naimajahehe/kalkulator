# kalkulator.py - Kalkulator sederhana
from utilitas import format_hasil, pangkat, modulus, akar


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: pembagian dengan nol"
    return round(a / b, 2)


if __name__ == "__main__":
    print("Kalkulator Sederhana")
    print(format_hasil("+", 2, 3, tambah(2, 3)))
    print(format_hasil("-", 10, 4, kurang(10, 4)))
    print(format_hasil("*", 6, 7, kali(6, 7)))
    print(format_hasil("/", 10, 3, bagi(10, 3)))
    print(format_hasil("^", 2, 10, pangkat(2, 10)))
    print(format_hasil("%", 17, 5, modulus(17, 5)))
    print(format_hasil("sqrt", 16, "", akar(16)))
