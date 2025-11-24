# Nama File : IsAChar.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 9 September 2025
# Deskripsi : 

# Definisi dan Spesifikasi
# IsCharA : int -> bool
#   {IsCharA(x) adalah predikat untuk menghasilkan true apabila character yang dimasukkan adalah 'A'}

# Realisasi
def IsCharA(x:int) -> bool:
    if x == 'A':
        return True
    else:
        return False

print (IsCharA('A')) #True
print (IsCharA('a')) #False
print (IsCharA('b')) #False
