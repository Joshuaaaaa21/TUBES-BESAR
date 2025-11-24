# Nama File : perpangkatan.py
# Pembuat : Joshua Briliant Suryana - 24060125120048
# Tanggal : 8 Oktober 2025
# Deskripsi : Fungsi Rekursif Perpangkatan

def perpangkatan(a,b):
    if b == 0:
        return 1
    else :
        return a*perpangkatan(a,b-1)

print(perpangkatan(2,3))
print(perpangkatan(2,4))
print(perpangkatan(2,5))