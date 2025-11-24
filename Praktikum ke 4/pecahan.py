# Nama File  : pecahan.py
# Pembuat     : Joshua Briliant Suryana 
# Tanggal     : 6 Oktober 2025
# Deskripsi   : Perhitungan pecahan

# Definisi dan Spesifikasi Type
# type Pecahan : <n : int >= 0, d : int > 0>
#   {<n >= 0, d > 0> n adalah pembilang (numerator) dan d adalah penyebut (denumerator). Penyebut Pecahan tidak boleh nol.}
# Realisasi:
type Pecahan = tuple[int, int]

# Definisi dan Spesifikasi Konstruktor
# MakeP: integer >= 0, integer > 0 -> Pecahan
#   {MakeP(x,y) membentuk sebuah pecahan dari bilangan x dan penyebut y, dengan x dan y integer}
# Realisasi:
def MakeP(n : int, d : int) -> Pecahan :
    return (n, d)

# Definisi dan Spesifikasi Selektor
# getPembilang : Pecahan -> integer >= 0
#   {getPembilang(p) memberikan numerator pembilang n dari pecahan tersebut}
# getPenyebut : Pecahan -> integer > 0
#   {getPenyebut(p) memberikan denumerator penyebut d dari pecahan tersebut}
# Realisasi:
def getPembilang(p : Pecahan) -> int :
    return p[0]
def getPenyebut(p : Pecahan) -> int :
    return p[1]

# Definisi dan Spesifikasi Operator
# { Operator Aritmatika Pecahan }
# AddP : 2 Pecahan -> Pecahan
#   {AddP(p1, p2) memberikan hasil penjumlahan pecahan p1 dan p2}
# SubP : 2 Pecahan -> Pecahan
#   {SubP(p1, p2) memberikan hasil pengurangan pecahan p1 dan p2}
# MulP : 2 Pecahan -> Pecahan
#   {MulP(p1, p2) memberikan hasil perkalian pecahan p1 dan p2}
# DivP : 2 Pecahan -> Pecahan
#   {DivP(p1, p2) memberikan hasil pembagian pecahan p1 dan p2}
# RealP : Pecahan -> float
#   {RealP(p) menuliskan bilangan pecahan dalam notasi desimal}
# Realisasi:
def AddP(p1 : Pecahan, p2 : Pecahan) -> Pecahan :
    return MakeP(getPembilang(p1) * getPenyebut(p2) + getPembilang(p2) * getPenyebut(p1), getPenyebut(p1) * getPenyebut(p2))
def SubP(p1 : Pecahan, p2 : Pecahan) -> Pecahan :
    return MakeP(getPembilang(p1) * getPenyebut(p2) - getPembilang(p2) * getPenyebut(p1), getPenyebut(p1) * getPenyebut(p2))
def MulP(p1 : Pecahan, p2 : Pecahan) -> Pecahan :
    return MakeP(getPembilang(p1) * getPembilang(p2), getPenyebut(p1) * getPenyebut(p2))
def DivP(p1 : Pecahan, p2 : Pecahan) -> Pecahan :
    return MakeP(getPembilang(p1) * getPenyebut(p2), getPenyebut(p1) * getPembilang(p2))
def RealP(p : Pecahan) -> float :
    return getPembilang(p) / getPenyebut(p) 

# Definisi dan Spesifikasi Predikat
# IsEq : 2 Pecahan -> boolean
#   {IsEq(p1,p2) true jika p1 = p2, Membandingkan apakah dua buah pecahan sama nilainya}
# IsLtP : 2 Pecahan -> boolean
#   {IsLtP(p1,p2) true jika p1 < p2, Membandingkan apakah pecahan p1 lebih kecil nilainyadari p2}
# IsGtP : 2 Pecahan -> boolean
#   {IsGtP(p1,p2) true jika p1 > p2, Membandingkan apakah pecahan p1 lebih besar nilainya dari p2}
# Realisasi:
def IsEq(p1 : Pecahan, p2 : Pecahan) -> bool :
    return getPembilang(p1) * getPenyebut(p2) == getPembilang(p2) * getPenyebut(p1)
def IsLtP(p1 : Pecahan, p2 : Pecahan) -> bool :
    return getPembilang(p1) * getPenyebut(p2) < getPembilang(p2) * getPenyebut(p1)
def IsGtP(p1 : Pecahan, p2 : Pecahan) -> bool :
    return getPembilang(p1) * getPenyebut(p2) > getPembilang(p2) * getPenyebut(p1)

# Aplikasi :
print(AddP(MakeP(1,2), MakeP(1,4))) # (6, 8)
print(SubP(MakeP(1,2), MakeP(1,4))) # (2, 8)
print(MulP(MakeP(1,2), MakeP(1,4))) # (1, 8)
print(DivP(MakeP(1,2), MakeP(1,4))) # (4, 2)
print(RealP(MakeP(1,4))) # 0.25
print(IsEq(MakeP(1,2), MakeP(2,4))) # True
print(IsLtP(MakeP(1,2), MakeP(2,3))) # True
print(IsGtP(MakeP(2,3), MakeP(1,2))) # True