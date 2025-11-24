
# Definisi dan Spesifikasi
# ============================
# Aljabar : 3 real -> real
#   { Aljabar(a, b, c) menghitung hasil pembagian akar lebih besar dengan akar lebih kecil
# dari persamaan kuadrat ax^2 + bx + c = 0. Jika a = 0, diskriminan < 0, atau akar terkecil yang menjadi penyebut = 0,
# mengembalikan -999. }

# x2 : 3 real -> real
#   { x2(a, b, c) menghitung akar kedua dari persamaan kuadrat ax^2 + bx + c = 0. }

# x1 : 3 real -> real
#   { x1(a, b, c) menghitung akar pertama dari persamaan kuadrat ax^2 + bx + c = 0. }

# diskriminan : 3 real -> real
#   { diskriminan(a, b, c) menghitung nilai diskriminan dari persamaan kuadrat ax^2 + bx + c = 0. }

# maks2 : 2 real -> real
#   { maks2(x, y) mengembalikan nilai maksimum dari x dan y. }

# min2 : 2 real -> real
#   { min2(x, y) mengembalikan nilai minimum dari x dan y. }

# Realisasi
# ============================
def min2(x, y):
    return x if x <= y else y

def maks2(x, y):
    return x if x >= y else y

def diskriminan(a, b, c):
    return (b*b) - (4*a*c)

def x1(a, b, c):
    return ((-b) + (diskriminan(a, b, c)**0.5)) / (2*a)

def x2(a, b, c):
    return ((-b) - (diskriminan(a, b, c)**0.5)) / (2*a)

def Aljabar(a, b, c):
    if (a == 0) or diskriminan(a, b, c) < 0 or min2(x1(a, b, c), x2(a,b,c)) == 0:
        return -999
    return maks2(x1(a, b, c), x2(a,b,c)) / min2(x1(a, b, c), x2(a,b,c))
    
# Aplikasi
# ============================
print(Aljabar(1, -5, 6)) # 1.5   -> akar 3 dan 2, 3/2 = 1.5
print(Aljabar(1, 2, 1)) # 1.0   -> akar -1 dan -1, -1/-1 = 1
print(Aljabar(0, 2, 1)) # -999  -> a = 0
print(Aljabar(1, 0, 1)) # -999  -> diskriminan < 0
print(Aljabar(1, -1, 0)) # -999  -> salah satu akar = 0
