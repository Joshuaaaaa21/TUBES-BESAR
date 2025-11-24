# Nama File : pengurangan.py
# Pembuat : Joshua Briliant Suryana - 24060125120048
# Tanggal : 8 Oktober 2025
# Deskripsi : Fungsi Rekursif Pengurangan

# Note :
# a - b
def pengurangan(a,b):
    if b == 0 :
        return a
    else :
        return pengurangan(a - 1, b - 1)
    
print(pengurangan(5,3))
print(pengurangan(10,4))