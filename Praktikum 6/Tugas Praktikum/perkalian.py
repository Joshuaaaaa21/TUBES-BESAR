# Nama File : perkalian.py
# Pembuat : Joshua Briliant Suryana - 24060125120048
# Tanggal : 8 Oktober 2025
# Deskripsi : Fungsi Rekursif Perkalian

def perkalian(a,b) :
    if b == 0:
        return 0
    elif b < 0:
        return -a + perkalian(a,b+1)
    else:
        return a + perkalian(a,b-1)
    
print(perkalian(5,3))
print(perkalian(5,10))
print(perkalian(5,5))
print(perkalian(5,-2))
print(perkalian(-5,-3))