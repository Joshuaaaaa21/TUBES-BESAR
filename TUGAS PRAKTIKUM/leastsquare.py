# Nama fILE: leastsquare.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 2 September 2025
# Deskripsi : menentukan nilai jarak dari kedua titik koordinat kartesian     

# Definisi dan spesifikasiS
# LS : 4 real -> real
# {LS(x1,x2,y1,y2) adalah jarak antara dua buah titik (x1,x2) dengan (y1,y2) }
# dif2 : 2 real -> real
# {dif(x,y) adalah kuadrat dari selisih antara x dan y }
# fx2 : real -> real
# { FX2 (x) adalah hasil kuadrat dari x }

# Realisasi
def fx2(x : float) -> float :
    return x*x
def dif2(x : float, y: float) -> float :
    return fx2(x-y)
def LS(x1 : float, y1: float, x2:float , y2: float) -> float :
    return (dif2(y2,y1) + dif2(x2,x1)) ** 0.5

print(LS(1,3,5,6))
print(LS(2,6,10,9))