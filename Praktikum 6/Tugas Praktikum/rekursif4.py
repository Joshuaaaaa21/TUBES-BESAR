# Nama File : pembagian.py
# Pembuat : Joshua Briliant Suryana - 24060125120048   
# Tanggal : 8 Oktober 2025
# Deskripsi : Fungsi Rekursif Penjumlahan semua Bilangan dari deret ke-n
# Deret : 1 + 4 + 9 + 16 + 25 + ... + n^2

def rekursif(a):
    if a == 0:
        return 1
    else:
        return rekursif(a - 1) + a*a

print(rekursif(1))
print(rekursif(2))
print(rekursif(3))
print(rekursif(4))
print(rekursif(5))