from list_24060125120041 import *

#---------------------------------------------
# 2.1 Tipe Mahasiswa (Mhs)

# Mhs: <nim: string, nama: string>
# {<nim, nama> adalah data yang berisi nim dan nama}.
type Mhs = tuple[str, str]

# MakeMhs: <string, string> → Mhs
# {MakeMhs(nim, nama) membuat objek Mhs dengan NIM nim dan nama}
def MakeMhs(a: str, b:str):
  return (a,b)

# GetNIM: Mhs → string
# {GetNIM(M) mengambil NIM dari mahasiswa M}
def getNIM(a: Mhs):
  return a[0]

# GetNama: Mhs → string
# {GetNama(M) mengambil nama dari mahasiswa M}
def getNama(a: Mhs):
  return a[1]
 
#---------------------------------------------
# 2.2 Tipe Mata Kuliah (Matkul)

# MatKul: <namamk: string, sks: integer, nilai: list of real>
# {<namamk, sks, nilai> adalah data yang berisi namamk, sks, dan list 
# nilai (0–4) yang terurut naik. Nilai terakhir adalah nilai akhir.}
type MatKul = tuple[str, int, list]

# MakeMatkul: <string, integer, list of real> → Matkul
# {MakeMatkul(nama, sks, listNilai) membuat objek Matkul dengan nama
# mata kuliah nama, jumlah SKS sks, dan list nilai listNilai}
def MakeMatKul(a: str, b: int, c: list):
  return (a,b,c)

# GetNamaMK: Matkul → string
# {GetNamaMK(MK) mengambil nama mata kuliah dari MK}
def getNamaMK(a: MatKul):
  return a[0]

# GetSKS: Matkul → integer
# {GetSKS(MK) mengambil jumlah SKS dari MK}
def getSKS(a: MatKul):
  return a[1]

# GetNilai: Matkul → list of real
# {GetNilai(MK) mengambil list nilai dari MK}
def getNilai(a: MatKul):
  return a[2]

# NilaiSekarangMK: Matkul → real
# {NilaiSekarangMK(MK) mengambil nilai akhir dari MK.
# Jika list kosong → −1.0, jika tidak → elemen terakhir}
def NilaiSekarangMK(a: MatKul):
  if getNilai(a) == []:
    return -1.0
  else:
    return getNilai(a)[-1]
  
# SudahAmbilMK: Matkul → boolean
# {SudahAmbilMK(MK) mengembalikan True jika list nilai MK tidak kosong}
def SudahAmbilMK(a: MatKul):
  return getNilai(a) != []

# Revisi Ojan ============================================
# MengulangMK: Matkul → boolean
# {MengulangMK(MK) mengembalikan True jika panjang list nilai MK > 1}
def MengulangMK(a: MatKul):
  return NbElmt(getNilai(a)) > 1

# LulusMK: Matkul → boolean
# {LulusMK(MK) mengembalikan True jika nilai akhir MK ≥ 2.0}
def LulusMK(a: MatKul):
  return NilaiSekarangMK(a) >= 2.0

#---------------------------------------------
# 2.3 Tipe Transkrip (Transkrip)

# Transkrip: <mhs: Mhs, listMatkul: list of Matkul>
# {Transkrip adalah data yang berisi data mahasiswa dan daftar mata kuliahnya.}
type Transkrip = tuple[Mhs, list[MatKul]]

# MakeTranskrip: <Mhs, list of Matkul> → Transkrip
# {MakeTranskrip(M, listMK) membuat objek Transkrip dengan data
# mahasiswa M dan list mata kuliah listMK}
def MakeTranskrip(a: Mhs, b: list[MatKul]):
  return (a,b)

# GetMhs: Transkrip → Mhs
# {GetMhs(T) mengambil data mahasiswa dari transkrip T}
def getMhs(a: Transkrip):
  return a[0]

# GetListMatkul: Transkrip → list of Matkul
# {GetListMatkul(T) mengambil list mata kuliah dari transkrip T}
def getListMatKul(a: Transkrip):
  return a[1]

type STranskrip = list

def MakeSTranskrip(a: list):
  return []

def CariMatkul(a: Transkrip, b: str):
  if IsEmpty(getListMatKul(a)):
    return False
  else:
    if getNamaMK(FirstElmt(getListMatKul(a))) == b:
      return FirstElmt(getListMatKul(a))
    else:
      return CariMatkul(MakeTranskrip(getMhs(a), Tail(getListMatKul(a))), b)

# TotalSKSLulus: Transkrip → integer
# {TotalSKSLulus(T) menjumlahkan seluruh SKS dari mata kuliah yang lulus
# (nilai ≥ 2.0) pada transkrip T}

def TotalSKSLulus(a: Transkrip):
  if NbElmt(getListMatKul(a)) == 0:
      return 0
  else: 
    if LulusMK(FirstElmt(getListMatKul(a))):
      return getSKS(FirstElmt(getListMatKul(a))) + TotalSKSLulus((getMhs(a), Tail(getListMatKul(a))))
    else:
      return TotalSKSLulus((getMhs(a), Tail(getListMatKul(a))))

a = MakeMhs("234.345.567", "Danish")
b = MakeMatKul("Daspro", 3, [])
c = MakeMatKul("Dasis", 4, [2.8, 3.5])
d = MakeTranskrip(a, [b, c])

print(TotalSKSLulus(d))

# JumlahMatkulMengulang: Transkrip → integer
# {JumlahMatkulMengulang(T) menghitung jumlah mata kuliah yang
# diulang (panjang list nilai > 1) pada transkrip T}
def JumlahMatkulMengulang(a: Transkrip):
  if IsEmpty(getListMatKul(a)):
    return 0
  else:
    if MengulangMK(FirstElmt(getListMatKul(a))):
      return 1 + JumlahMatkulMengulang(MakeTranskrip(getMhs(a), Tail(getListMatKul(a))))
    else:
      return JumlahMatkulMengulang(MakeTranskrip(getMhs(a), Tail(getListMatKul(a))))
    
# IPKTranskrip: Transkrip → real
# {IPKTranskrip(T) menghitung IPK dari transkrip T dengan rumus:
# sigma (NilaAkhir × SKS) / sigma(SKS)}
def totalSKS(a: list[MatKul]):
  if IsEmpty(a):
    return 0
  else:
    return getSKS(FirstElmt(a)) + totalSKS(Tail(a))
  
def totalNilaiAkhirxSKS(a: list[MatKul]):
  if IsEmpty(a) :
    return 0
  else:
    return (getSKS(FirstElmt(a)) * NilaiSekarangMK(FirstElmt(a))) + totalNilaiAkhirxSKS(Tail(a))

def IPKTranskrip(a: Transkrip):
  return totalNilaiAkhirxSKS(getListMatKul(a)) / totalSKS(getListMatKul(a))
  # else :
  #   firstElement = FirstElmt(getListMatKul(a))
  #   rekursif = IPKTranskrip((getMhs(a), Tail(getListMatKul(a))))
  #   return (NilaiSekarangMK(firstElement) * getSKS(firstElement) + rekursif) / (getSKS(firstElement) + rekursif)

# AddTranskrip: <SetTranskrip,Transkrip> →SetTranskrip
# {AddTranskrip(S,T) menambahkan transkrip T ke akhirSetTranskrip S
# jika NIM mahasiswa pada T belum ada di S.
# Jika sudah ada, tidak ditambahkan}
def AddTranskrip(S: STranskrip, T: Transkrip):
  if IsEmpty(S):
    return [T]
  elif getNIM(getMhs(FirstElmt(S))) == getNIM(getMhs(T)):
    return S
  else:
    return konsi(FirstElmt(S), AddTranskrip(Tail(S), T))

#AddNilaiMatkul: <SetTranskrip, string, string, real> →
# SetTranskrip
# {AddNilaiMatkul(S, nim, namaMK, nilai) menambahkan nilai baru nilai ke
# mata kuliah namaMK pada transkrip mahasiswa dengan NIM nim di
# SetTranskrip S}

def AddNilaiMatkul(S: STranskrip, nim: str, namaMK: str, nilai: float):
  if IsEmpty(S):
    return []
  else:
    if getNIM(getMhs(FirstElmt(S))) == nim:
      return konsi(MakeTranskrip(getMhs(FirstElmt(S)), _AddNilaiMatkulToList(getListMatKul(FirstElmt(S)), namaMK, nilai)), AddNilaiMatkul(Tail(S), nim, namaMK, nilai))
    else:
      return konsi(FirstElmt(S), AddNilaiMatkul(Tail(S), nim, namaMK, nilai))

def _AddNilaiMatkulToList(listMK, namaMK, nilai):
  if IsEmpty(listMK):
    return []
  else:
    if getNamaMK(FirstElmt(listMK)) == namaMK:
      return konsi(MakeMatKul(getNamaMK(FirstElmt(listMK)), getSKS(FirstElmt(listMK)),getNilai(FirstElmt(listMK)) + [nilai]),Tail(listMK))
    else:
      return konsi(FirstElmt(listMK), _AddNilaiMatkulToList(Tail(listMK), namaMK, nilai))

# BAGIAN TESTING/UJI COBA
a = MakeMhs("234.345.567", "Danish")
b = MakeMatKul("Daspro", 3, [])               
c = MakeMatKul("Dasis", 3, [2.8, 3.5])   
f = MakeMatKul("Diskrit", 4, [2.0, 3.0, 4.0])     
d = MakeTranskrip(a, [f, b, c])
i = AddTranskrip([], d)

print(d)