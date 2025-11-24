# Nama File: garis.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 3 Oktober 2025
# Deskripsi : Bentukan tipe bentukan Garis dengan fungsi Operator dan Predikat.

# Definisi dan Spesifikasi Type
type Point = tuple[float ,float]
# type Point : <x : real, y : real>
#   {<x,y> x adalah titik absis dan y adalah titik ordinat}
type Garis = tuple[Point, Point]
# type Garis : <Point, Point>
#   {<Point, Point> Point adalah suatu titik yang memiliki absis dan ordinat.}

# Definisi dan Spesifikasi Konstruktor
# MakePoint : 2 real ->  Point
#   {MakePoint(x,y) membentuk tipe data Point dari input  (x,y)}
# MakeGaris : 2 Point ->  Garis
#   {MakeGaris(p1,p2) membentuk tipe data Garis dari input  (p1,p2)}
# Realisasi :
def MakePoint(x : float, y : float) -> Point :
    return (x,y)
def MakeGaris(p1 : Point, p2 : Point) -> Garis :
    return (p1,p2)

# Definisi dan Spesifikasi Selektor
# getAbsis(p) : Point -> Real
#   {getAbsis(p) mengembalikan absis dari point(p)}
# getOrdinat(p) : Point -> real
#   {getOrdinat(p) mengembalikan ordinat dari point (p)}
# getPoint1(g) : Garis -> Point
#   {getPoint1(g) mengembalikan titik pertama dari garis g}
# getPoint2(g) : Garis -> Point
#   {getPoint2(g) mengembalikan titik kedua dari garis g}

#Realisasi :
def getAbsis(p : Point) -> float :
    return p[0]
def getOrdinat(p : Point) -> float :
    return p[1]
def getPoint1(g : Garis) -> Point :
    return g[0]
def getPoint2(g : Garis) -> Point :
    return g[1]

# Definisi dan Spesifikasi Operator
# PanjangGaris : Garis -> real
#   {PanjangGaris(g) akan mengembalikan panjang garis g}
# Gradien : Garis -> real
#   {Gradien(g) akan mengembalikan gradien garis g}

# Realisasi :
def PanjangGaris(g : Garis) -> float :
    return ((getAbsis(getPoint2(g)) - getAbsis(getPoint1(g)))** 2 + (getOrdinat(getPoint2(g)) - (getOrdinat(getPoint1(g))))**2)**0.5
# PanjangGaris(g : Garis) -> float :
# MakeGaris(MakePoint(getAbsis(getPoint1(g)), getOrdinat(getPoint1(g))), MakePoint(getAbsis(getPoint2(g)), getOrdinat(getPoint2(g)))) -> float :
def Gradien(g : Garis) -> float :
    if ((getAbsis(getPoint1(g)) - getAbsis(getPoint2(g))) == 0) :
        return float('inf')
    else :
        return (getOrdinat(getPoint2(g)) - getOrdinat(getPoint1(g))) / (getAbsis(getPoint2(g)) - getAbsis(getPoint1(g)))

# Definisi dan Spesifikasi Predikat 
# IsSejajar : Garis, Garis -> boolean
#   {IsSejajar(g1, g2) akan mengembalikan true jika garis g1 sejajar dengan garis g2}   

# Realisasi :
def IsSejajar(g1 : Garis, g2 : Garis ) -> bool :
    return Gradien(g1) == Gradien(g2)

# Aplikasi :
print(PanjangGaris(MakeGaris(MakePoint(2,4), MakePoint(4,4)))) #2.0
print(Gradien(MakeGaris(MakePoint(0,0), MakePoint(2,2)))) #1.0
print(IsSejajar(MakeGaris(MakePoint(0,0), MakePoint(2,2)), MakeGaris(MakePoint(0,1), MakePoint(2,3)))) #True