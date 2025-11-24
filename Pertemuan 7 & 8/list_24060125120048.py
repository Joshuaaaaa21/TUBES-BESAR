# Nama : Joshua Briliant Suryana
# NIM : 24060125120048
# Tanggal : 4 November 2025

# DEFINISI DAN SPESIFIKASI TYPE
# Konstruktor menambahkan elemen di awal, notasi prafix
# type List: [] atau [e o List]
# Konstruktor menambahkan elemen di akhir, notasi postfix
# type List: [] atau [List o e]

#============================
# DEFINISI DAN SPESIFIKASI KONSTRUKTOR
# Konso : elemen, List -> List
#   {Konso(e, L) menghasilkan sebuah List dari e dan L, denganan e sebagai elemen pertama L.}
# Realisasi :
def Konso(e, L):
    return [e] + L
# Aplikasi :
print(Konso(1, [2,3,4])) # [1,2,3,4]
# Konsi : List, elemen -> List
#   {Konsi(L, e) menghasilkan sebuah List dari L dan e, dengan e sebagai elemen terakhir L.}
# Realisasi :
def Konsi(L, e):
    return L + [e]
# Aplikasi :
print(Konsi([1,2,3], 4)) # [1,2,3,4]
#============================
# DEFINISI DAN SPESIFIKASI SELEKTOR
# FirstElmt(L) : List tidak kosong -> elemen
#   {FirstElmt(L) mengembalikan elemen pertama dari L.}
# Realisasi :
def FirstElmt(L):
    return L[0]
# Aplikasi :
print(FirstElmt([1,2,3,4])) # 1
# LastElmt(L) : List tidak kosong -> elemen
#   {LastElmt(L) mengembalikan elemen terakhir dari L.}
# Realisasi :
def LastElmt(L):
    return L[-1]
# Aplikasi :
print(LastElmt([1,2,3,4])) # 4
# Head(l) : List tidak kosong -> List
#   {Head(L) mengembalikan List L tanpa element terakhir dari L, dapat menghasilkan List kosong.}
# Realisasi :
def Head(L):
    return L[:-1]
# Aplikasi :
print(Head([1,2,3,4])) # [1,2,3]
# Tail(L) : List tidak kosong -> List
#   {Tail(L) mengembalikan List L tanpa element pertama dari L, dapat menghasilkan List kosong.}
# Realisasi :
def Tail(L):
    return L[1:]
# Aplikasi :
print(Tail([1,2,3,4])) # [2,3,4]
#============================

# UJI COBA
def O(L) :
    return L[1:3:2]
print(O([1,2,3,4,5])) # [2]

#============================
# DEFINISI DAN SPESIFIKASI PREDIKAT
# IsEmpty(L) : List -> Boolean
#   {IsEmpty(L) benar jika L adalah List kosong.}
# Realisasi :
def IsEmpty(L):
    return L == []
# Aplikasi :
print(IsEmpty([])) # True
print(IsEmpty([1,2,3])) # False
# IsOneElmt(L) : List -> Boolean
#   {IsOneElmt(L) benar jika L adalah List yang hanya memiliki satu elemen.}
# Realisasi :
def IsOneElmt(L):
    if IsEmpty(L):
        return False
    else:
        return Tail(L) == [] or Head(L) == []
# Aplikasi :
print("\nAplikasi IsOneElmt")
print(IsOneElmt([])) # False
print(IsOneElmt([1])) # True
print(IsOneElmt([1,2])) # False
print("====================")
#============================
# DEFINISI DAN SPESIFIKASI FUNGSI YANG MENGOPERASIKAN LIST
# NbElmt(L) : List -> Integer
#   {NbElmt(L) menghasilkan banyaknya elemen dalam List L.}
def NbElmt(L):
    if IsEmpty(L):
        return 0
    else:
        return 1 + NbElmt(Tail(L))
# Aplikasi :
print(NbElmt([])) # 0
print(NbElmt([2,7])) # 2
print(NbElmt([83, 202, 79, 44])) # 4

#----------------TUGAS LATIHAN----------------
# ElmtKeN: integer ≥ 0, List -> elemen
#  {ElmtKeN(N, L) menghasilkan elemen ke-N dari list L.}
def ElmtKeN(N : int, L : list) -> int:
    if N < 0 or N >= NbElmt(L):
        return "Nilai N di luar jangkauan"
    if N == 0:
        return FirstElmt(L)
    else:
        return ElmtKeN(N-1, Tail(L))
# IsMember: elemen, List -> boolean
#  {IsMember(X, L) bernilai True apabila X merupakan elemen dari List.}
def IsMember(x : int ,L : list) -> bool:
    if IsEmpty(L):
        return False
    else : 
        if FirstElmt(L) == x :
            return True
        else:
            return IsMember(x, Tail(L))
# Copy: List -> List
#  {Copy(L) menghasilkan List yang identik dengan list asal.}
def Copy(L : list) -> list:
    if IsEmpty(L) :
        return []
    else:
        return Konso(FirstElmt(L), Copy(Tail(L)))
# Inverse: List -> List
#  {Inverse(L) menghasilkan list L yang dibalik, yaitu yang urutan elemennya adalah kebalikan dari list awal.}
def Inverse(L):
    if IsEmpty(L) :
        return []
    else :
        return Konso(LastElmt(L), Inverse(Head(L)))
# Konkat: 2 List -> List
#  {Konkat(L1, L2) menghasilkan List yang merupakan hasil konkatenasi 
#   list L1 dan L2.}
def Konkat(L1 : list, L2 : list) -> list:
    if IsEmpty(L1):
        return L2
    else:
        return Konso(FirstElmt(L1), Konkat(Tail(L1), L2))
# SumElmt(L): List of integer -> integer
#  {SumElmt(L) menghasilkan bilangan bulat yang merupakan jumlah 
#   nilai dari seluruh elemen L.}
def SumElmt(L : list) -> int :
    if IsEmpty(L) :
        return 0
    else:
        return FirstElmt(L) + SumElmt(Tail(L))
# AvgElmt(L): List of integer -> real
#  {AvgElmt(L) menghasilkan bilangan riil yang merupakan rata-rata nilai dari seluruh elemen L.}
def AvgElmt(L : list) -> float:
    if IsEmpty(L):
        return 0.0
    else :
        return (FirstElmt(L) + SumElmt(Tail(L)))/NbElmt(L)
# MaxElmt(L): List of integer -> integer
#  {MaxElmt(L) mengembalikan elemen dengan nilai maksimum dari list L.}
def MaxElmt(L : list) -> int:
    if IsEmpty(L) :
        return 0
    elif IsOneElmt(L) :
        return FirstElmt(L)
    elif FirstElmt(L) > LastElmt(L) :
        return MaxElmt(Head(L))
    else:
        return MaxElmt(Tail(L))
# MaxNB: List of integer -> <integer, integer >= 1>
#  {MaxNB(L) menghasilkan tipe bentukan yang berisikan bilangan maksimum pada list L dan seberapa banyak bilangan itu muncul di dalam list.}
type Hasil = tuple[int, int]
def MakeHasil(M : int, J : int) -> Hasil :
    return (M, J)
def CountElemt(N : int, L : list) -> int:
    if IsEmpty(L):
        return 0
    elif FirstElmt(L) == N :
        return 1 + CountElemt(N, Tail(L))
    else :
        return 0 + CountElemt(N, Tail(L))
def MaxNB(L : list) -> tuple[int,int]:
    if IsEmpty(L) :
        return None
    elif IsOneElmt(L) :
        return MakeHasil(FirstElmt(L), 1)
    else :
        return MakeHasil(MaxElmt(L), CountElemt(MaxElmt(L), L))
# AddList: 2 List of integer -> List
#  {AddList(L1, L2) menghasilkan list baru yang setiap elemennya adalah hasil penjumlahan setiap elemen di L1 dan L2 pada posisi yang sama.}
def Addlist(L1 : list, L2: list) -> list:
    if NbElmt(L1) != NbElmt(L2) :
        return None
    elif IsEmpty(L1) and IsEmpty(L2) :
        return []
    else :
        return Konso(FirstElmt(L1) + FirstElmt(L2), Addlist(Tail(L1), Tail(L2)))
# IsPalindrom: List of character -> boolean
#  {IsPalindrom(L) bernilai True jika L merupakan kata palindrom, yakni kata yang sama jika dibaca dari kiri atau kanan.}
def IsPalindrom(L: list ) -> bool :
    if IsEmpty(L) :
        return None
    else:
        return L == Inverse(L)
    
def IsEqual(L1,L2) -> bool :
    if IsEmpty(L1) and IsEmpty(L2) :
        return True
    elif FirstElmt(L1) == FirstElmt(L2) :
        return IsEqual(Tail(L1), Tail(L2))
    else :
        False

#========================
# Aplikasi
print("\n=========================================")
print("Aplikasi ElmtKeN")
print(ElmtKeN(1,[1,2,3,4,5])) # 2
print(ElmtKeN(0,[1,2,3,4,5])) # 1
print(ElmtKeN(5,[1,2,3,4,5])) # 2
print("=========================================")
print("Aplikasi IsMember")
print(IsMember(2,[4,5,6,7,2])) # True
print(IsMember(3,[4,5,6,7,2])) # False
print(IsMember(4,[])) # False
print("=========================================")
print("Aplikasi Copy")
print(Copy([1,2,3])) # [1,2,3]
print(Copy([5,6,9,10,11])) # [5,6,9,10,11]
print(Copy([])) # []
print("=========================================")
print("Aplikasi Inverse")
print(Inverse([1,2,3])) # [3,2,1]
print(Inverse([])) # []
print(Inverse([1,2,3,5,6])) # [6,5,3,2,1]
print("=========================================")
print("Aplikasi Konkat")
print(Konkat([1,2],[3,4])) # [1,2,3,4]
print(Konkat([],[])) # []
print(Konkat([5,6,7],[])) # [5,6,7]
print("=========================================")
print("Aplikasi SumElmt")
print(SumElmt([1,2,3])) #6
print(SumElmt([])) #0
print(SumElmt([5,10,15])) #30
print("=========================================")
print("Aplikasi AvgElmt")
print(AvgElmt([2,4,6])) #4.0
print(AvgElmt([5,10,15,20])) #12.5
print(AvgElmt([])) #0.0
print("=========================================")
print("Aplikasi MaxElmt")
print(MaxElmt([1,5,3,4,2])) #5
print(MaxElmt([7,7,8,7,7])) #8
print(MaxElmt([])) #0
print("=========================================")
print("Aplikasi MaxNB")
print(MaxNB([1,2,3,2,4,2])) #(4,1)
print(MaxNB([5,5,5,5])) #(5,4)
print(MaxNB([])) #None
print("=========================================")
print("Aplikasi AddList")
print(Addlist([1,2,3],[2,3,4])) # [3,5,7]
print(Addlist([5,6,7],[8,9,10])) # [13,15,17]
print(Addlist([],[])) # []
print("=========================================")
print("Aplikasi IsPalindrom")
print(IsPalindrom(['a','b','a'])) # True
print(IsPalindrom(['r','a','c','e','c','a','r'])) # True
print(IsPalindrom(['a','b','c'])) #False
print(IsPalindrom([])) # None
print("=========================================")