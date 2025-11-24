# Nama fILE: hurufA.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 30 September 2025
# Deskripsi : Tipe Bentukan Point

# Definisi Point
# type Point : <x : real, y : real>
#   {<x, y> adalah tipe bentukan point pada koordinat kartesian}

type Point = tuple[float, float]

# Definisi dan Spesifikasi Konstruktor
# MakePoint : 2 real ->  point
#   {MakePoint(x,y) membentuk tipe data point dari input  (x,y)}
# Realisasi :
def MakePoint(x : float, y : float)-> Point :
    return (x,y)

# Definisi dan Spesifikasi Selektor
# getAbsis(p) : Point -> Real
#   {getAbsis(p) mengembalikan absis dari point(p)}
# getOrdinat(p) : Point -> real
#   {getOrdinat(p) mengembalikan ordinat dari point (p)}
# Realisasi :
def getAbsis(p : Point) -> float :
    return p[0] # Karena Absis di indeks pertama, maka p[0]
def getOrdinat(p : Point) -> float :
    return p[1] # Karena Ordinat di indekskedua, maka p[1]

# Definisi dan Spesifikasi Operator
# JarakTitik : 2 Point -> real
#   {JarakTitik(t1,t2) akan mengembalikan jarak titik t1 ke t2}
# Realisasi :
def JarakTitik(t1 : Point, t2 : Point) -> float :
    return (
        (getAbsis(t1) - getAbsis(t2)) ** 2 +
        (getOrdinat(t1) - getOrdinat(t2)) ** 2
    ) ** 0.5

# Kuadran: Point -> integer[1..4]
#   {Kuadran(t) akan mengembalikan di kuadran mana titik t berada. Asumsikan t bukan titik origin.}
def Kuadran(t: Point) -> int:
    if getAbsis(t) > 0 and getOrdinat(t) > 0 : 
        return 1
    elif getAbsis(t) < 0 and getOrdinat(t) > 0 : 
        return 2
    elif getAbsis(t) < 0 and getOrdinat(t) < 0 : 
        return 3
    else : #getAbsis(t) > 0 and getOrdinat(t) < 0 : 
        return 4
    
# Definisi dan Spesifikasi Predikat
# IsTitikOrigin: Point -> boolean
#   {isTitikOrigin(t) menentukan apakah t merupakan titik origin}
# Realisasi :
def isTitikOrigin(t:Point)-> bool:
    return getAbsis(t) == 0 and getOrdinat(t) == 0

# Definisi Predikat isEqualTitik
# isEqualTitik : 2 Point -> boolean
#   {isEqualTitik(t1, t2) menentukan apakah 21 dan 2 ekivalen}
# Realisasi :
def isEqualTitik(t1 : Point, t2 : Point) -> bool:
    return getAbsis(t1) == getAbsis(t2) and getOrdinat(t1) == getOrdinat(t2)

# Aplikasi :
print (MakePoint(2, 7))
print (getAbsis(MakePoint(2, 7)))
print (getOrdinat(MakePoint(2, 7)))
print (JarakTitik(MakePoint(4, 3), MakePoint(0,0)))
print (Kuadran(MakePoint(-4, 2)))
print (isTitikOrigin(MakePoint(2, 7)))
print (isEqualTitik(MakePoint(2, 7), MakePoint(2,7)))
#print (JarakTitik(4, 3))
#print (Kuadran(MakePoint(-4, 2)))
#print (isTitikOrigin(MakePoint(2, 7)))
