# Nama File  : waktu.py
# Pembuat     : Joshua Briliant Suryana 
# Tanggal     : 6 Oktober 2025
# Deskripsi   : Tipe bentukan Waktu (24 jam)

# Definisi dan Spesifikasi Type
type Waktu = tuple[int, int, int]
# type Waktu : <j : int, m : int, d : int>
#   {<j, m, d> j adalah jam, m adalah menit, d adalah detik}
#   {j, m, d masing-masing bernilai integer dan 0 <= j <= 23, 0 <= m <= 59, 0 <= d <= 59}

# Definisi dan Spesifikasi Konstruktor
# MakeWaktu : 3 integer -> Waktu
#   {MakeWaktu(j,m,d) membentuk tipe data Waktu dari input (j,m,d)}
# Realisasi:
def MakeWaktu(j : int, m : int, d : int) -> Waktu :
    return (j, m, d)

# Definisi dan Spesifikasi Selektor
# getJam : Waktu -> integer [0..23]
# getMenit : Waktu -> integer [0..59]
# getDetik : Waktu -> integer [0..59]
# Realisasi:
def getJam(w : Waktu) -> int :
    return w[0]
def getMenit(w : Waktu) -> int :
    return w[1]
def getDetik(w : Waktu) -> int :
    return w[2]

# Definisi dan Spesifikasi Operator
# DetikSinceMidnight : Waktu -> integer
#   {DetikSinceMidnight(w) mengembalikan banyaknya detik sejak pukul 00:00:00}
# Realisasi:
def DetikSinceMidnight(w : Waktu) -> int :
    return getJam(w) * 3600 + getMenit(w) * 60 + getDetik(w)

# Definisi dan Spesifikasi Predikat
# IsHalfDay : Waktu -> boolean
#   {IsHalfDay(w) mengembalikan true jika w adalah waktu pada pukul 12:00:00 / Tengah Hari}
# IsBefore : 2 Waktu -> boolean
#   {IsBefore(w1, w2) mengembalikan true jika w1 adalah waktu sebelum w2}
# IsAfter : 2 Waktu -> boolean
#   {IsAfter(w1, w2) mengembalikan true jika w1 adalah waktu setelah w2}
# Realisasi:
def IsHalfDay(w : Waktu) -> bool :
    return getJam(w) == 12 and getMenit(w) == 0 and getDetik(w) == 0
def IsBefore(w1 : Waktu, w2 : Waktu) -> bool :
    return DetikSinceMidnight(w1) < DetikSinceMidnight(w2)
def IsAfter(w1 : Waktu, w2 : Waktu) -> bool :
    return DetikSinceMidnight(w1) > DetikSinceMidnight(w2)

# Aplikasi :
print(DetikSinceMidnight(MakeWaktu(9,20,30))) # 33330
print(IsHalfDay(MakeWaktu(12,0,0))) # True
print(IsBefore(MakeWaktu(9,20,30), MakeWaktu(10,20,30))) # True
print(IsAfter(MakeWaktu(9,20,30), MakeWaktu(10,20,30))) # True  