# Nama/NIM: Joshua Brilian Suryana
# Tanggal: 6 Oktober 2025

# Definisi Point
# type Point: <x: real, y: real>
#     {<x, y> adalah tipe bentukan point pada koordinat kartesian.}
type Point = tuple[float, float]

# -------------------------------------
# Definisi dan Spesifikasi Konstruktor
# MakePoint: 2 real -> point
#     {MakePoint(x, y) membentuk tipe data point dari input (x, y).}
# Realisasi:
def MakePoint(x: float, y: float) -> Point:
    return (x, y)

# -------------------------------------
# Definisi dan Spesifikasi Selektor
# getAbsis(p): Point -> real
#     {getAbsis(p) mengembalikan absis dari point (p).}
# getOrdinat(p): Point -> real
#     {getOrdinat(p) mengembalikan ordinat dari point (p).}
# Realisasi:
def getAbsis(p: Point) -> float:
    return p[0]
def getOrdinat(p: Point) -> float:
    return p[1]

def Mirror(P: Point, RF: str):
    if RF=="X":
        return MakePoint(getAbsis(P) , -getOrdinat(P))
    elif RF=="Y" :
        return MakePoint(-getAbsis(P) , getOrdinat(P))
    
def DivineMirror(P: Point, RF: str, RT: int) -> Point:
    if getAbsis(P) == 0.0 and getOrdinat(P) == 0.0 :
        return MakePoint(0.0,0.0)
    elif RF == "X" :
            if RT==0:
                return MakePoint(getAbsis(Mirror(P,RF)), getOrdinat(Mirror(P,RF)))
            elif RT==90:
                return MakePoint(-getOrdinat(Mirror(P,RF)), getAbsis(Mirror(P,RF)))
            elif RT==180:
                return MakePoint(-getAbsis(Mirror(P,RF)),-getOrdinat(Mirror(P,RF)))
            elif RT==270:
                return MakePoint(getOrdinat(Mirror(P,RF)), -getAbsis(Mirror(P,RF)))
            elif RT==360:
                return MakePoint(getAbsis(Mirror(P,RF)), getOrdinat(Mirror(P,RF)))
            
    else:
        if RT == 0:
            return MakePoint(getAbsis(Mirror(P,RF)), getOrdinat(Mirror(P,RF)))
        elif RT == 90:
            return MakePoint(-getOrdinat(P), -getAbsis(P))
        elif RT == 180:
            return MakePoint(getAbsis(P), -getOrdinat(P))
        elif RT == 270:
            return MakePoint(getOrdinat(P), getAbsis(P))
        elif RT == 360 :
            return MakePoint(-getAbsis(P), getOrdinat(P))
        else :
            return MakePoint(getAbsis(P), getOrdinat(P))

# --
# DENGAN INI SAYA MENYATAKAN BAHWA SAYA MENGERJAKAN SENDIRI TANPA BANTUAN KECERDASAN ARTIFISAL
# --
# JANGAN DIUBAH
print(eval(input()))