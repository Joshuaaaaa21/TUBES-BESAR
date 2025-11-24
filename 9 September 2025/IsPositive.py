# Nama File : IsPositive.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 9 September 2025
# Deskripsi : Mengecek bilangan tersebut lebih dari 0 maka true, jika kurang dari 0 maka false

# Definisi dan Spesifikasi
# IsPositive : int -> bool
#   {IsPositive(x) adalah predikat untuk mengecek apakah bilangan yang dimasukkan adalah bilangan lebih dari 0 atau tidak}

# Realisasi
def IsPositive(x:int) -> bool:
    if x > 0:
        return True
    else:
        return False
    
print(IsPositive(5))  #True
print(IsPositive(0))  #False
print(IsPositive(-5)) #False
