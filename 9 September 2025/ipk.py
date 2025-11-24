# Nama File : ipk.py
# Pembuat : Joshua Briliant Suryana
# Tanggal : 9 September 2025
# Deskripsi : Membuat kumpulan nilai memiliki bobot sesuai persen an IPK

# Definisi dan Spesifikasi
# IPK: 5 int -> int
#   {IPK(a,b,c,d,e) adalah fungsi penggabungan 5 nilai yang di input menghasilkan jumlah nilai yang berbobot}
# AP: int -> int
#   {AP(a) adalah fungsi untuk menghitung bobot nilai Aktivitas Partisipatif sebesar 10%}
# Tugas: int -> int
#   {Tugas(b) adalah fungsi untuk menghitung bobot nilai Tugas sebesar 20%}
# Proyek: int -> int
#   {Proyek(c) adalah fungsi untuk menghitung bobot nilai Proyek sebesar 40%}
# UTS: int -> int
#   {UTS(d) adalah fungsi untuk menghitung bobot nilai UTS sebesar 15%}
# UAS: int -> int
#   {UAS(e) adalah fungsi untuk menghitung bobot nilai UASA sebesar 15%}


# Realisasi
def AP(a:int) -> int :
    return (a*0.1)
def Tugas(b:int) -> int :
    return (b*0.2)
def Proyek(c:int) -> int :
    return (c*0.4)
def UTS(d:int) -> int :
    return (d*0.15)
def UAS(e:int) -> int :
    return (e*0.15)

def IPK(a:int,b:int,c:int,d:int,e:int) -> int :
    return (AP(a) + Tugas(b) + Proyek(c) + UTS(d) + UAS(e))

# Aplikasi
print(IPK(4,3,4,3,4)) #3.65
print(IPK(4,3,3,2,4)) #3.1
print(IPK(4,4,4,3,4)) #3.85