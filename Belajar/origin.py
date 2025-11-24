# Nama fILE: origin.py
# Pembuat : Joshua Briliant Suryana
# Tanggal: 2 September 2025
# Deskripsi : Menentukan nilai boolean dari nilai bilangan real yang mewakili titik origin(0,0)        

# Definisi dan spesifikasi
# IsOrigin? : real,real -> boolean

# Realisasi
def isOrigin(x: float, y: float) -> bool:
    return x==0 and y==0

print(isOrigin(1,0))
print(isOrigin(0,1))
print(isOrigin(0,0))