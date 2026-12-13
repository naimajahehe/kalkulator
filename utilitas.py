# utilitas.py - fungsi bantu

def format_hasil(operasi, a, b, hasil):
    return f"{a} {operasi} {b} = {hasil}"


def pangkat(a, b):
    return a ** b
# Penulis: Muhammad Naim


def modulus(a, b):
    if b == 0:
        return "Error: modulus dengan nol"
    return a % b


def akar(a):
    if a < 0:
        return "Error: akar bilangan negatif"
    return round(a ** 0.5, 2)
