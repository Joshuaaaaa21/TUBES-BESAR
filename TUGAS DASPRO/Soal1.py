# Nama File : Soal1.py
# Pembuat : Joshua Briliant Suryana - 24060125120048
# Tanggal : 9 Oktober 2025
# Deskripsi : Menentukan posisi titik terhadap lingkaran

# Definisi dan Spesifikasi :
# lingkaran : 5 integer -> string
#   {lingkaran (a,b,x,y,r) menentukan posisi titik (x,y) terhadap lingkaran berpusat di (a,b) dengan jari-jari r, dengan ketentuan:
# "Titik berada di dalam lingkaran" jika determinan ((x-a)^2 + (y-b)^2)^0.5 < r,
# "Titik berada di tepi lingkaran" jika determinan ((x-a)^2 + (y-b)^2)^0.5 = r,
# "Titik berada di luar lingkaran" jika determinan ((x-a)^2 + (y-b)^2)^0.5 > r}

# Realisasi:
def lingkaran(a,b,x,y,r):
    if (((x-a)**2 + (y-b)**2)**0.5) < r :
        return "Titik berada di dalam lingkaran"
    elif (((x-a)**2 + (y-b)**2)**0.5) == r :
        return "Titik berada di tepi lingkaran"
    else:
        return "Titik berada di luar lingkaran"

# Aplikasi
print(lingkaran(0,0,1,1,5)) # "Titik berada di dalam lingkaran"
print(lingkaran(0,0,3,4,5)) # "Titik berada di tepi lingkaran"
print(lingkaran(0,0,6,0,5)) #"Titik berada di luar lingkaran"