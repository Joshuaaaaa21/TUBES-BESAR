# Nama File : pembagian.py
# Pembuat : Joshua Briliant Suryana - 24060125120048   
# Tanggal : 8 Oktober 2025
# Deskripsi : Fungsi Rekursif Pembagian

# Note : Hanya menerima pembagian positif dan bilangan kelipatan
def pembagian(a,b):
    if a == 0 :
        return 0
    else :
        return 1 + pembagian(a - b, b)
    
print(pembagian(4,2))
print(pembagian(10,2))
print(pembagian(6,2))