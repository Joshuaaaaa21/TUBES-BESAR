# Fungsi IsLinier2 untuk menentukan apakah suatu himpunan vektor di R2 linier atau tidak
# Fungsi IsLinier3 untuk menentukan apakah suatu himpunan vektor di R3 linier atau tidak
# Dengan menggunakan konsep aditifitas dan homogenitas

# ======================================================
# Aditifitas2: F(u + v) = F(u) + F(v)
def FU(x,y) : # Fungsi F(u) = x, x+y, x-y
    return x, x+y, x-y
def FUPLUSFV2(x1,y1,x2,y2): # Fungsi F(u) + F(v)    
    return x1+x2, x1+x2+y1+y2, x1+x2-y1-y2

def Aditifitas2(x1, y1, x2, y2):
    return FU(x1 + x2, y1 + y2) == FUPLUSFV2(x1, y1, x2, y2)
# ======================================================

# ======================================================
# Homogenitas2: F(k * u) = k * F(u)
def FUMULK2(k,x,y): # Fungsi F(k * u)
    fx = FU(x,y)
    return k*fx[0],k*fx[1],k*fx[2]
def FKMULFU2(k,x,y): # Fungsi k * F(u)
    fu = FU(x,y)
    return k*fu[0], k*fu[1], k*fu[2]
def Homogenitas2(k,x,y):
    return FUMULK2(k,x,y) == FKMULFU2(k,x,y)
# ======================================================

# ======================================================
# Aditifitas3: F(u + v) = F(u) + F(v)
def FU3(x,y,z) : # Fungsi F(u) = x, y, z
    return x, y, z
def FUPLUSFV3(x1,y1,z1,x2,y2,z2): # Fungsi F(u) + F(v)    
    return x1+x2, y1+y2, z1+z2

def Aditifitas3(x1, y1, z1, x2, y2, z2):
    return FU3(x1 + x2, y1 + y2, z1 + z2) == FUPLUSFV3(x1, y1, z1, x2, y2, z2)
# ======================================================

# ======================================================
# Homogenitas3: F(k * u) = k * F(u)
def FUMULK3(k,x,y,z): # Fungsi F(k * u)
    fx = FU3(x,y,z)
    return k*fx[0],k*fx[1],k*fx[2]
def FKMULFU3(k,x,y,z): # Fungsi k * F(u)
    fu = FU3(x,y,z)
    return k*fu[0], k*fu[1], k*fu[2]
def Homogenitas3(k,x,y,z):
    return FUMULK3(k,x,y,z) == FKMULFU3(k,x,y,z)
# ======================================================

# ======================================================
# IsLinier2: Mengecek apakah fungsi linier atau tidak di R2
def isLinier2(k,x1,y1,x2,y2)  :
    if Aditifitas2(x1, y1, x2, y2) and Homogenitas2(k,x1,y1) and Homogenitas2(k,x2,y2):
        return True
    else :
        return False
# ======================================================

# ======================================================
# IsLinier3: Mengecek apakah fungsi linier atau tidak di R3
def isLinier3(k,x1,y1,z1,x2,y2,z2)  :
    if Aditifitas3(x1, y1, z1, x2, y2, z2) and Homogenitas3(k,x1,y1,z1) and Homogenitas3(k,x2,y2,z2):
        return True
    else :
        return False
# ======================================================

# ======================================================
# Aplikasi :
print("Apakah Linier? Dimensi 2")
print(isLinier2(4,3,2,1,2)) # True
print(isLinier2(2,2,3,4,5)) # True
print(isLinier2(1,2,5,7,2)) # True
print("Apakah linier? Dimensi 3")
print(isLinier3(2,2,2,2,3,3,3)) # True
print(isLinier3(3,1,2,3,4,5,6)) # True
print(isLinier3(2, 5, 0, 0, 10, 3, 4)) # True
# ======================================================