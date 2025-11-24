# Nama fILE: hurufA.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 2 September 2025
# Deskripsi : Menentukan nilai boolean character apakah bernilai A          

# Definisi dan spesifikasi
# IsAnA : character    boolean
# {IsAnA (C) benar jika c adalah karakter (huruf) ‘A’ }


# Realisasi
def isAnA(c : str) -> bool :
    return c == 'A'

print(isAnA(1))
print(isAnA('A'))
print(isAnA('a'))