# Nama File : 
# Pembuat :
# Tanggal :
# Deskripsi :

# Definisi dan Spesifikasi




# Realisasi
def max2_conditional(x:int,y:int) -> int:
    if x >= y:
        return x
    else:
        return y
    
# Aplikasi
print(max2_conditional(4,6))
print(max2_conditional(6,4))

def max3(a:int, b:int, c:int) -> int:
    if a>b:
        if a>c:
            return a
        else:
            return c
    else:
        if b>c:
            return b
        else:
            return c

print(max3(4,1,2))
print(max3(6,10,22))
print(max3(10,3,100))
