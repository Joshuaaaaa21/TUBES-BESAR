# Nama File : TugasPreUTS_JoshuaBriliantSuryana_24060125120048_C1.py
# Pembuat : Joshua Briliant Suryana - 24060125120048   
# Tanggal : 8 Oktober 2025
# Deskripsi : Tugas Praktikum Pre UTS C1

print("==== Pembagian Rekursif ====")
# Note : Hanya menerima pembagian positif dan bilangan kelipatan
def pembagian(a,b):
    if a == 0 :
        return 0
    else :
        return 1 + pembagian(a - b, b)
    
print(pembagian(4,2))
print(pembagian(10,2))
print(pembagian(6,2))

print("\n==== Perkalian Rekursif ====")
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

print("\n==== Perpangkatan Rekursif ====")
def perpangkatan(a,b):
    if b == 0:
        return 1
    else :
        return a*perpangkatan(a,b-1)

print(perpangkatan(2,3))
print(perpangkatan(2,4))
print(perpangkatan(2,5))

print("\n==== Pembagian Rekursif ====")
def pembagian2(a,b):
    if a < b:
        return 0
    else:
        return 1 + pembagian2(a - b, b)
print(pembagian2(20,4))
print(pembagian2(15,3))
print(pembagian2(9,2))

print("\n==== Soal Nomor 5 Rekursif ====")
# Bilangan : 3, 6, 9, 12, 15, 18,... 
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

print("\n==== Soal Nomor 6 Rekursif ====")
# Bilangan : 1,2,4,8,16,32,...
def rekursif(a):
    if a == 0:
        return 1
    else:
        return rekursif(a-1)*2

print(rekursif(2))
print(rekursif(4))
print(rekursif(8))

print("\n==== Soal Nomor 7 Rekursif ====")
# Deret : 1 + 2 + 3 + 4 + 5 + ... + n

def rekursif(a):
    if a == 0:
        return 1
    else:
        return rekursif(a-1) + 1

print(rekursif(2))
print(rekursif(5))
print(rekursif(10))

print("\n==== Soal Nomor 8 Rekursif ====")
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