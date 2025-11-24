# Nama fILE: valid.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 2 September 2025
# Deskripsi : Menentukan nilai boolean dari nilai bilangan integer yang lebih kecil dari 5 atau lebih besar dari 500        

# Definisi dan spesifikasi
# IsValid? : integer    boolean
# {IsValid? (x) benar jika (x) bernilai lebih kecil 5 atau lebih besar dari 500 }


# Realisasi
def isValid(x: int) -> bool:
    return x < 5 or x > 500

print(isValid(5))
print(isValid(500))
print(isValid(0))
print(isValid(5001))