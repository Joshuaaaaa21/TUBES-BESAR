# Nama File : pembagian.py
# Pembuat : Joshua Briliant Suryana - 24060125120048   
# Tanggal : 8 Oktober 2025
# Deskripsi : Fungsi Rekursif Bilangan ke-n
# Bilangan : 1,2,4,8,16,32,...

def rekursif(a):
    if a == 0:
        return 1
    else:
        return rekursif(a-1)*2

print(rekursif(2))
print(rekursif(4))
print(rekursif(8))