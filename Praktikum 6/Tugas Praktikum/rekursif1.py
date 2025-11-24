# Nama File : pembagian.py
# Pembuat : Joshua Briliant Suryana - 24060125120048   
# Tanggal : 8 Oktober 2025
# Deskripsi : Fungsi Rekursif Bilangan ke-n
# Bilangan : 3, 6, 9, 12, 15, 18,... 

# Note :
# Bilangan ke-a
def rekursif(a):
    if a == 0:
        return 3
    else :
        return rekursif(a-1) + 3

print(rekursif(0)) 
print(rekursif(1)) 
print(rekursif(0)) 
print(rekursif(25)) 