# Nama/NIM: Joshua Briliant Suryana/24060125120048
# Tanggal: 30 September 2025

# Definisi TanggalXaverich
# type TanggalXaverich: <hari: int, bulan: int, tahun: int>
# {<hari,bulan,tahun> adalah sebuah Tanggal Xaverich}
type TanggalXaverich = tuple[int, int, int]

# -------------------------------------
# Definisi dan Spesifikasi Konstruktor
# MakeTanggalXaverich: 3 integer -> TanggalXaverich
# {MakeTanggalXaverich(hari,bulan,tahun) membentuk sebuah tanggal pada planet Xaverich}
# Realisasi:
def MakeTanggalXaverich(hari: int, bulan: int, tahun: int) -> TanggalXaverich:
    return (hari, bulan, tahun)

# -------------------------------------
# Definisi dan Spesifikasi Selektor
# hari(TX): TanggalXaverich -> int
#     {hari(TX): memasukkan hari pada tanggal tersebut}
# bulan(TX): TanggalXaverich -> int
#     {bulan(TX) memasukkan bulan pada tanggal tersebut}
# tahun(TX): TanggalXaverich -> int
#     {tahun(TX) memasukkan tahun pada tanggal tersebut}
# Realisasi:
def hari(TX: TanggalXaverich) -> int:
    return TX[0]
def bulan(TX: TanggalXaverich) -> int:
    return TX[1]
def tahun(TX: TanggalXaverich) -> int:
    return TX[2]
    
def ClassifyXaverichDate(d):
    if (tahun(d)%21 == 0) and (hari(d)==7):
        return "Hari Pengingat"
    if (bulan(d) == 1 or bulan(d) == 2 or bulan(d) == 3 or bulan(d) == 4):
        if(hari(d) % 2 == 1):
            return "Hari Kerja"
        elif(hari(d) % 2 == 0):
            return "Hari Libur"
    elif (bulan(d) == 5 or bulan(d) == 6 or bulan(d) == 7 or bulan(d) == 8):
        if (hari(d) % 3 == 0):
            return "Hari Istirahat"
        else:
            return "Hari Produktif"
    elif (bulan(d) == 9 or bulan(d) == 10 or bulan(d) == 11 or bulan(d) == 12 or bulan(d) == 13):
        if (hari(d) % 2 == 1):
            return "Hari Pengingat"
        elif (hari(d) % 2 == 0):
            return "Hari Biasa"

    

# --
# DENGAN INI SAYA MENYATAKAN BAHWA SAYA MENGERJAKAN SENDIRI TANPA BANTUAN KECERDASAN ARTIFISAL
# --
# JANGAN DIUBAH
print(eval(input()))