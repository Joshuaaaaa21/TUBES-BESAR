# Nama fILE: Positive.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 2 September 2025
# Deskripsi : Menentukan nilai boolean positive suatu bilangan          

# Definisi dan spesifikasi
# IsPositif? : integer  ->  boolean
# {IsPositif? (x) benar jika x positif }


# Realisasi
def isPositive(x : int) -> bool :
    return x >= 0

print(isPositive(1))
print(isPositive(0))
print(isPositive(-1))