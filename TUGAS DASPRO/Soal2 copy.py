# Nama File : Soal1.py
# Pembuat : Joshua Briliant Suryana - 24060125120048
# Tanggal : 9 Oktober 2025
# Deskripsi : Pengembangan Sistem Dinas Perhubungan menilai kelayakan kendaraan

# =========================================
# Definisi dan Spesifikasi Type :
# type Kendaraan : <NP : string, Jenis : string{"Mobil", "Bus", "Truk"}, TP : integer, BB : string{"Bensin", "Solar"}>
#   {<NP, Jenis, TP, BB> NP adalah nomor kendaraan, Jenis adalah jenis kendaraan, TP adalah tahun pembuatan kendaraan, BB adalah bahan bakar kendaraan}
# type Pengemudi : <NMP : string, Umur : integer, SIM : boolean, PA : integer>
#   {<NMP, Umur, SIM, PA> NMP adalah nama pengemudi, Umur adalah umur pengemudi, SIM adalah status kepemilikan SIM pengemudi (Punya / Tidak), PA adalah jumlah pelanggaran aktif yang dimiliki pengemudi}
# type UjiEmisi : <CO : real, HC : real, Lulus : boolean>
#   {<CO, HC, Lulus> CO adalah kadar CO hasil uji emisi (g/km), HC adalah kadar HC hasil uji emisi (ppm), Lulus adalah status kelulusan uji emisi (Lulus / Tidak)}
# type UjiKeselamatan : <Rem : boolean, Lampu : boolean, Ban : boolean>
#   {<Rem, Lampu, Ban> Rem adalah status kelayakan rem (Layak / Tidak), Lampu adalah status kelayakan lampu (Layak / Tidak), Ban adalah status kelayakan ban (Layak / Tidak)}
# type StatusKendaraan : <NP : string, NMP : string, Status : string{"Layak Jalan", "Perlu Perbaikan", "Tidak Layak"}>
#   {<NP, NMP, Status> NP adalah nomor kendaraan, NMP adalah nama pengemudi, Status adalah status kelayakan kendaraan}
# =========================================

# Realisasi:
type Kendaraan = tuple[str, str , int, str]
type Pengemudi = tuple[str, int, bool, int]
type UjiEmisi = tuple[float, float, bool]
type UjiKeselamatan = tuple[bool, bool, bool]
type StatusKendaraan = tuple[str, str, str]

# =========================================
# Definisi dan Spesifikasi Konstruktor :
# MakeKendaraan : string, string{"Mobil", "Bus", "Truk"}, integer, string{"Bensin", "Solar"} -> Kendaraan
#   {MakeKendaraan(NomorPolisi, Jenis, TahunPembuatan, BahanBakar) membentuk tipe data Kendaraan dari input (NomorPolisi, Jenis, TahunPembuatan, BahanBakar)}
# MakePengemudi : string, integer, boolean, integer -> Pengemudi
#   {MakePengemudi(NamaPengemudi, Umur, SIM, pelanggaranAktif) membentuk tipe data Pengemudi dari input (NamaPengemudi, Umur, SIM, pelanggaranAktif)}
# MakeUjiEmisi : real, real, boolean -> UjiEmisi
#   {MakeUjiEmisi(CO, HC, Lulus) membentuk tipe data UjiEmisi dari input (CO, HC, Lulus)}
# MakeUjiKeselamatan : boolean, boolean, boolean -> UjiKeselamatan
#   {MakeUjiKeselamatan(Rem, Lampu, Ban) membentuk tipe data UjiKeselamatan dari input (Rem, Lampu, Ban)}
# MakeStatusKendaraan : string, string, string{"Layak Jalan", "Perlu Perbaikan", "Tidak Layak"} -> StatusKendaraan
#   {MakeStatusKendaraan(NomorPolisi, NamaPengemudi, Status) membentuk tipe data StatusKendaraan dari input (NomorPolisi, NamaPengemudi, Status)}
# =========================================
# Realisasi:
def MakeKendaraan(NomorPolisi : str, Jenis : str, TahunPembuatan : int, BahanBakar : str) -> Kendaraan :
    return (NomorPolisi, Jenis, TahunPembuatan, BahanBakar)
def MakePengemudi(NamaPengemudi : str, Umur : int, SIM : bool, pelanggaranAktif : int) -> Pengemudi :
    return (NamaPengemudi, Umur, SIM, pelanggaranAktif)
def MakeUjiEmisi(CO : float, HC : float, Lulus : bool) -> UjiEmisi :
    return (CO, HC, Lulus)
def MakeUjiKeselamatan(Rem : bool, Lampu : bool, Ban : bool) -> UjiKeselamatan :
    return (Rem, Lampu, Ban)
def MakeStatusKendaraan(NomorPolisi : str, NamaPengemudi : str, Status : str) -> StatusKendaraan :
    return (NomorPolisi, NamaPengemudi, Status)

# =========================================
# Definisi dan Spesifikasi Selektor :
# getNomorPolisi(k) : Kendaraan -> string
#   {getNomorPolisi(k) mengembalikan NomorPolisi dari kendaraan k}
# getJenis(k) : Kendaraan -> string{"Mobil", "Bus", "Truk"}
#   {getJenis(k) mengembalikan Jenis dari kendaraan k}
# getTahunPembuatan(k) : Kendaraan -> integer
#   {getTahunPembuatan(k) mengembalikan Tahun dari kendaraan k}
# getBahanBakar(k) : Kendaraan -> string{"Bensin", "Solar"}
#   {getBahanBakar(k) mengembalikan Bahan Bakar yang digunakan Kendaraan k}
# getNamaPengemudi(k) : Pengemudi -> string
#   {getNamaPengemudi(p) mengembalikan NamaPengemudi dari pengemudi p}
# getUmur(p) : Pengemudi -> integer
#   {getUmur(p) mengembalikan Umur dari pengemudi p}
# getSIM(p) : Pengemudi -> boolean
#   {getSIM(p) mengembalikan SIM dari pengemudi p}
# getPelanggaranAktif(p) : Pengemudi -> integer
#   {getPelanggaranAktif(p) mengembalikan PelanggaranAktif dari pengemudi p}
# getCO(ue) : UjiEmisi -> real
#   {getCO(ue) mengembalikan CO dari uji emisi ue}
# getHC(ue) : UjiEmisi -> real
#   {getHC(ue) mengembalikan HC dari uji emisi ue}
# getLulus(ue) : UjiEmisi -> boolean
#   {getLulus(ue) mengembalikan Lulus dari uji emisi ue}
# getRem(uk) : UjiKeselamatan -> boolean
#   {getRem(uk) mengembalikan Rem dari uji keselamatan uk}
# getLampu(uk) : UjiKeselamatan -> boolean
#   {getLampu(uk) mengembalikan Lampu dari uji keselamatan uk}
# getBan(uk) : UjiKeselamatan -> boolean
#   {getBan(uk) mengembalikan Ban dari uji keselamatan uk}
# getStatus(sk) : StatusKendaraan -> string{"Layak Jalan", "Perlu Perbaikan", "Tidak Layak"}
#   {getStatus(sk) mengembalikan Status dari status kendaraan sk}
# =========================================

# Realisasi:
def getNomorPolisi(k : Kendaraan) -> str :
    return k[0]
def getJenis(k : Kendaraan) -> str :
    return k[1]
def getTahunPembuatan(k : Kendaraan) -> int :
    return k[2]
def getBahanBakar(k: Kendaraan) -> str :
    return k[3]
def getNamaPengemudi(p : Pengemudi) -> str :
    return p[0]
def getUmur(p : Pengemudi) -> int :
    return p[1]
def getSIM(p : Pengemudi) -> bool :
    return p[2]
def getPelanggaranAktif(p : Pengemudi) -> int :
    return p[3]
def getCO( ue : UjiEmisi) -> float :
    return ue[0]
def getHC(ue : UjiEmisi) -> float :
    return ue[1]
def getLulus(ue : UjiEmisi) -> bool :
    return ue[2]
def getRem(uk : UjiKeselamatan) -> bool :
    return uk[0]
def getLampu(uk : UjiKeselamatan) -> bool :
    return uk[1]
def getBan(uk : UjiKeselamatan) -> bool :
    return uk[2]
def getStatus(sk : StatusKendaraan) -> str :
    return sk[2]

# =========================================
# Definisi dan Spesifikasi Fungsi :
# KelayakanKendaraan : Kendaraan, Pengemudi, UjiEmisi, UjiKeselamatan -> StatusKendaraan
#   {KelayakanKendaraan(k, p, ue, uk) menentukan kelayakan kendaraan k yang dikemudikan oleh pengemudi p berdasarkan kriteria yang tekah ditentukan, dengan hasil:
# "Layak Jalan" jika semua kriteria terpenuhi, "Perlu Perbaikan" jika ada kriteria yang perlu diperbaiki, "Tidak Layak" jika ada kriteria yang tidak terpenuhi}
# =========================================

# Realisasi:
def KelayakanKendaraan(k : Kendaraan, p : Pengemudi, ue : UjiEmisi, uk : UjiKeselamatan) -> StatusKendaraan :
    sim = getSIM(p)
    namaPengemudi = getNamaPengemudi(p)
    pelanggaran = getPelanggaranAktif(p)

    nomorPolisi = getNomorPolisi(k)
    tahunPembuatan = getTahunPembuatan(k)
    bahanBakar = getBahanBakar(k)

    lulus = getLulus(ue)
    co = getCO(ue)
    hc = getHC(ue)

    rem = getRem(uk)
    lampu = getLampu(uk)
    ban = getBan(uk)

    if sim==False:
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Tidak Layak")
    elif pelanggaran >= 3:
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Tidak Layak")
    elif pelanggaran == 1 or pelanggaran == 2 :
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Perlu Perbaikan")
    elif tahunPembuatan < 2000:
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Tidak Layak")
    elif bahanBakar == "Solar" and tahunPembuatan < 2010:
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Perlu Perbaikan")
    elif lulus == False and (co > 2.5 or hc > 800):
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Tidak Layak")
    elif lulus == False and (co <= 2.5 or hc <= 800):
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Perlu Perbaikan")
    elif rem == False:
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Tidak Layak")
    elif lampu == False and ban == False:
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Perlu Perbaikan")
    else:
        return MakeStatusKendaraan(nomorPolisi, namaPengemudi, "Layak Jalan")
# =========================================

# Aplikasi :
print(KelayakanKendaraan (
    MakeKendaraan("B 1234 CD", "Mobil", 2015, "Bensin"), 
    MakePengemudi("Rado", 30, True, 0), 
    MakeUjiEmisi(1.5, 400, True), 
    MakeUjiKeselamatan(True, True, True))) # ("B 1234 CD", "Rado", "Layak Jalan")
print(KelayakanKendaraan (
    MakeKendaraan("B 5678 EF", "Bus", 2005, "Solar"), 
    MakePengemudi("Jojo", 45, True, 2), 
    MakeUjiEmisi(3.0, 900, False), 
    MakeUjiKeselamatan(True, False, True))) # ("B 5678 EF", "Jojo", "Perlu Perbaikan")
print(KelayakanKendaraan (
    MakeKendaraan("B 9101 GH", "Truk", 1995, "Solar"), 
    MakePengemudi("Farrel", 50, False, 1), 
    MakeUjiEmisi(4.0, 1000, False), 
    MakeUjiKeselamatan(False, True, False))) # ("B 9101 GH", "Farrel", "Tidak Layak")