from list_24060125120048 import *
# Nama : Joshua Briliant Suryana
# NIM : 24060125120048
# Ruang : C1
# Tanggal : 10 November 2025

#============================
# DEFINISI DAN SPESIFIKASI OPERASI LIST YANG DIPERLUKAN UNTUK SET
# Rember: elemen, List -> List
#  {Rember(x, L) menghapus sebuah elemen X dari list L.
#   Jika x ada di list L, maka elemen L berkurang 1.
#   Jika x tidak ada di list L maka L tetap.
#   List kosong tetap menjadi list kosong.}
# Realisasi:  
def Rember(x, L):
    if IsEmpty(L): # Basis
        return []
    else: # Rekurens
        if FirstElmt(L) == x:
            return Tail(L)
        else:
            return Konso(FirstElmt(L), Rember(x, Tail(L)))

#============================TUGAS============================
# DEFINISI DAN SPESIFIKASI OPERASI LIST YANG DIPERLUKAN UNTUK SET
# Rember2: elemen, List -> List
#  {Rember2(x, L) menghapus sebuah elemen dari list L.
#   Jika x ada di list L, maka elemen L berkurang 1.
#   Jika x tidak ada di list L, maka L tidak berubah.
#   List kosong tetap menjadi list kosong.}
def Rember2(x : int, L : list) -> list:
    if IsEmpty(L):
        return []
    else: 
        if LastElmt(L) == x:
            return Head(L)
        else:
            return Konsi(Rember2(x, Head(L)), LastElmt(L))
# Jawaban : Perbedaan dari Output Kedua Fungsi tersebut adalah posisi penghapusan elemen,
# pada Rember elemen yang dihapus adalah elemen pertama yang ditemukan dari depan,
# sedangkan pada Rember2 elemen yang dihapus adalah elemen pertama yang ditemukan dari belakang.
#=========================================================================
# MultiRember: elemen, List -> List
#  {MultiRember(x, L) menghapus semua kemunculan elemen x dari list L.
#   List baru yang dihasilkan tidak lagi memiliki elemen x.
#   List kosong tetap menjadi list kosong.}
def MultiRember(x : int, L : list) -> list:
    if IsEmpty(L): 
        return []
    else:
        if FirstElmt(L) == x:
            return MultiRember(x, Tail(L))
        else:
            return Konso(FirstElmt(L), MultiRember(x, Tail(L)))
#=========================================================================
# DEFINISI DAN SPESIFIKASI KONSTRUKTOR SET DARI LIST
# MakeSet_V1: List -> Set
#  {MakeSet_V1(L) membuat set dari list L dengan menghapus semua
#   elemen yang muncul lebih dari satu, menyisakan elemen yang 
#   sama yang terakhir muncul.}
def MakeSet_V1(L : list) -> set:
    if IsEmpty(L):
        return []
    else:
        if IsMember(FirstElmt(L), Tail(L)):
            return MakeSet_V1(Tail(L))
        else:
            return Konso(FirstElmt(L), MakeSet_V1(Tail(L)))
# MakeSet_V2: List -> Set
#  {MakeSet_V2(L) membuat set dari list L dengan menghapus semua
#   elemen yang muncul lebih dari satu, menyisakan elemen yang 
#   sama yang pertama muncul.}
def MakeSet_V2(L : list) -> set:
    if IsEmpty(L):
        return []
    else:
        if IsMember(LastElmt(L), Head(L)):
            return MakeSet_V2(Head(L))
        else:
            return Konsi(MakeSet_V2(Head(L)), LastElmt(L))
# Jawaban : Perbedaan dari Output Kedua Fungsi tersebut adalah elemen yang disisakan,
# pada MakeSet_V1 elemen yang disisakan adalah elemen yang terakhir muncul pada list,
# sedangkan pada MakeSet_V2 elemen yang disisakan adalah elemen yang pertama
#=========================================================================
# DEFINISI DAN SPESIFIKASI KONSTRUKTOR SET
# KonsoSet: elemen, Set -> Set
#  {KonsoSet(e, H) menambahkan elemen e sebagai elemen pertama dari set H
#   dengan syarat e belum merupakan anggota dari set H.}
def KonsoSet(e : int, H : set) -> set:
    if IsEmpty(H):
        return [e]
    else:
        if IsMember(e, H):
            return H
        else:
            return Konso(e, H)
#=========================================================================
# DEFINISI DAN SPESIFIKASI PREDIKAT
# IsSet: List -> boolean
#  {IsSet(L) bernilai True apabila list L merupakan sebuah set.}
def IsSet(L : list) -> bool:
    if IsEmpty(L):
        return True
    else:
        if IsMember(FirstElmt(L), Tail(L)):
            return False
        else:
            return IsSet(Tail(L))
#=========================================================================
# IsSubSet: 2 Set -> boolean
#  {IsSubset(H1, H2) bernilai True apabila H1 merupakan subset dari H2.}
def IsSubSet(H1 : set, H2 : set) -> bool :
    if IsEmpty(H1): 
        return True
    else: 
        if IsEmpty(H2):
            return False
        else:
            if IsMember(FirstElmt(H1), H2):
                return IsSubSet(Tail(H1), H2)
            else:
                return False
#=========================================================================
# IsEqualSet_V1: 2 Set -> boolean
#  {IsEqualSet_V1(H1, H2) bernilai True apabila H1 adalah 
#   set yang sama dengan H2, dengan mengecek bahwa H1 
#   merupakan subset dari H2, dan sebaliknya.}
def IsEqualSet_V1(H1 : set, H2 : set) -> bool:
    return IsSubSet(H1, H2) and IsSubSet(H2, H1)

# IsEqualSet_V2: 2 Set -> boolean
#  {IsEqualSet_V2(H1, H2) bernilai True apabila H1 adalah 
#   set yang sama dengan H2, dengan mengecek setiap elemen H1 
#   merupakan elemen dari H2 juga dan kedua set memiliki besar yang sama.}
def IsEqualSet_V2(H1 : set, H2 : set) -> bool:
    if IsEmpty(H1) and IsEmpty(H2):
        return True
    else:
        if NbElmt(H1) == NbElmt(H2):
            if IsMember(FirstElmt(H1),H2):
                return IsEqualSet_V2(Tail(H1), Rember(FirstElmt(H1), H2))
            else:
                return False
        else:
            return False
# Jawaban : Perbedaan dari Output Kedua Fungsi tersebut adalah cara pengecekan kesamaan set,
# pada IsEqualSet_V1 menggunakan fungsi IsSubSet untuk mengecek kesamaan,
# sedangkan pada IsEqualSet_V2 menggunakan pengecekan elemen satu per satu dan
# membandingkan besar set.
#=========================================================================
# IsIntersect: 2 Set -> boolean
#  {IsIntersect(H1, H2) bernilai True apabila H1 beririsan dengan H2.}
def IsIntersect(H1 : set, H2 : set) -> bool:
    if IsEmpty(H1) or IsEmpty(H2):
        return False
    else:
        if IsMember(FirstElmt(H1), H2):
            return True
        else:
            return IsIntersect(Tail(H1), H2)
#=========================================================================
# DEFINISI DAN SPESIFIKASI OPERASI TERHADAP SET
# MakeIntersect_H1: 2 Set -> Set
#  {MakeIntersect_H1(H1, H2) menghasilkan set baru yang berisikan
#   irisan antara elemen H1 dan H2, dengan elemen pertama H1 yang 
#   beririsan dengan H2 diprioritaskan untuk dimasukkan ke set yang baru.}
def MakeIntersect_H1(H1 : set, H2 : set) -> set:
    if IsEmpty(H1) or IsEmpty(H2):
        return []
    else:
        if IsMember(FirstElmt(H1), H2):
            return Konso(FirstElmt(H1), MakeIntersect_H1(Tail(H1), H2))
        else:
            return MakeIntersect_H1(Tail(H1), H2)
        
# MakeIntersect_H2: 2 Set -> Set
#  {MakeIntersect_H2(H1, H2) menghasilkan set baru yang berisikan
#   irisan antara elemen H1 dan H2, dengan elemen pertama H2 yang 
#   beririsan dengan H1 diprioritaskan untuk dimasukkan ke set yang baru.}\
def MakeIntersect_H2(H1 : set, H2 : set) -> set:
    if IsEmpty(H1) or IsEmpty(H2):
        return []
    else:
        if IsMember(FirstElmt(H2), H1):
            return Konso(FirstElmt(H2), MakeIntersect_H2(H1, Tail(H2)))
        else:
            return MakeIntersect_H2(H1, Tail(H2))
# Jawaban : Perbedaan dari Output Kedua Fungsi tersebut adalah prioritas konso pada elemen pertama,
# pada MakeIntersect_H1 prioritasnya pada elemen H1, sedangkan pada MakeIntersect_H2 prioritasnya pada elemen H2.
#=========================================================================
# MakeUnion_H1: 2 Set -> Set
#  {MakeUnion_H1(H1, H2) menghasilkan set baru yang merupakan
#   gabungan dari elemen H1 dan H2, dengan elemen H1 yang bukan merupakan
#   elemen H2 diletakkan di belakang sebagai elemen terakhir dari set baru.}
def MakeUnion_H1(H1 : set, H2 : set) -> set:
    if IsEmpty(H1):
        return H2
    else:
        if IsMember(FirstElmt(H1), H2):
            return MakeUnion_H1(Tail(H1), H2)
        else:
            return Konsi(MakeUnion_H1(Tail(H1),H2), FirstElmt(H1))
# MakeUnion_H2: 2 Set -> Set
#  {MakeUnion_H2(H1, H2) menghasilkan set baru yang merupakan
#   gabungan dari elemen H1 dan H2, dengan elemen H2 yang bukan merupakan
#   elemen H1 diletakkan di belakang sebagai elemen terakhir dari set baru.}
def MakeUnion_H2(H1 : set, H2 : set) -> set:
    if IsEmpty(H2):
        return H1
    else:
        if IsMember(FirstElmt(H2), H1):
            return MakeUnion_H2(H1, Tail(H2))
        else:
            return Konsi(MakeUnion_H2(H1,Head(H2)), LastElmt(H2))
# Jawaban : Perbedaan dari Output Kedua Fungsi tersebut adalah prioritas konkat pada elemen terakhir,
# pada MakeUnion_H1 prioritasnya pada elemen H1, sedangkan pada MakeUnion_H2 prioritasnya pada elemen H2.
#=========================================================================
# NBIntersect: 2 Set -> integer
#  {NBIntersect(H1, H2) menghasilkan jumlah elemen yang beririsan pada H1 dan H2
#   tanpa memanfaatkan fungsi MakeIntersect sebelumnya.}
def NBIntersect(H1 : set, H2 : set) -> int:
    if IsEmpty(H1) or IsEmpty(H2):
        return 0
    else:
        if IsMember(FirstElmt(H1), H2):
            return 1 + NBIntersect(Tail(H1), H2)
        else:
            return NBIntersect(Tail(H1), H2)
#=========================================================================
# NBUnion: 2 Set -> integer
#  {NBUnion(H1, H2) menghasilkan jumlah elemen gabungan pada H1 dan H2
#   tanpa memanfaatkan fungsi MakeUnion sebelumnya.
def NBUnion(H1 : set, H2 : set) -> int:
    if IsEmpty(H1):
        return NbElmt(H2)
    else:
        if IsMember(FirstElmt(H1), H2):
            return NBUnion(Tail(H1), H2)
        else:
            return 1 + NBUnion(Tail(H1), H2)
#=========================================================================

# Aplikasi :
print("============================TUGAS============================")
print("1. Fungsi Rember:")
print(Rember(2, [7, 2, 5, 2, 3])) #[7, 5, 2, 3]
print(Rember(2, [])) #[]
print(Rember(5, [3,5,4,3,6,7,5])) #[3, 4, 3, 6, 7, 5]
print("=============================================================")
print("1. Fungsi Rember2:")
print(Rember2(2, [7, 2, 5, 2, 3])) #[7, 2, 5, 3]
print(Rember2(2, [])) #[]
print(Rember2(5, [3,5,4,3,6,7,5])) #[3,5,4,3,6,7]
print("=============================================================")
print("2. Fungsi MultiRember:")
print(MultiRember(2, [7, 2, 5, 2, 3])) #[7, 5, 3]
print(MultiRember(2, [])) #[]
print(MultiRember(5, [3,5,4,2,5,6,7,5])) #[3,4,2,6,7]
print("=============================================================")
print("3. Fungsi MakeSet_V1:")
print(MakeSet_V1([1,2,3,2,4,1])) #[3,2,4,1]
print(MakeSet_V1([3,5,4,3,6,7,3,8])) #[5,4,6,7,3,8]
print(MakeSet_V1([])) #[]
print("3. Fungsi MakeSet_V2:")
print(MakeSet_V2([1,2,3,2,4,1])) #[1,2,3,4]
print(MakeSet_V2([3,5,4,3,6,7,3,8])) #[3,5,4,6,7,8]
print(MakeSet_V2([])) #[]
print("=============================================================")
print("4. Fungsi KonsoSet:")
print(KonsoSet(3, [1,2,3])) #[1,2,3]
print(KonsoSet(4, [1,2,3])) #[4,1,2,3]
print(KonsoSet(1, [])) #[1]
print("=============================================================")
print("5. Fungsi IsSet:")
print(IsSet([1,2,3])) #True
print(IsSet([1,2,2,3])) #False
print(IsSet([1,2,4,3,5,2,1,3])) #False
print(IsSet([])) #True
print("=============================================================")
print("6. Fungsi IsSubSet:")
print(IsSubSet([1,2], [1,2,3])) #True
print(IsSubSet([1,4], [1,2,3])) #False
print(IsSubSet([3,4,5], [1,2,3,6,7,5,4])) #True
print("=============================================================")
print("7. Fungsi IsEqual_V1")
print(IsEqualSet_V1([1,2,3], [1,2,3])) #True
print(IsEqualSet_V1([1,2,3], [3,2,1])) #True
print(IsEqualSet_V1([1,2,3], [1,2])) #False
print(IsEqualSet_V2([1,2,2,3],[1,2,3,3])) #False
print("7. Fungsi IsEqual_V2")
print(IsEqualSet_V2([1,2,3], [1,2,3])) #True
print(IsEqualSet_V2([1,2,3], [3,2,1])) #True
print(IsEqualSet_V2([1,2,3], [1,2])) #False
print(IsEqualSet_V2([1,2,2,3],[1,2,3,3])) #False
print("=============================================================")
print("8. Fungsi IsIntersect:")
print(IsIntersect([1,2,3], [4,5,6])) #False
print(IsIntersect([1,2,3], [3,4,5])) #True
print(IsIntersect([], [1,2,3])) #False
print("=============================================================")
print("9. Fungsi MakeIntersect_H1:")
print(MakeIntersect_H1([1,2,3], [2,3,4])) #[2,3]
print(MakeIntersect_H1([1,2,3], [4,5,6])) #[]
print(MakeIntersect_H1([3,2,4,1], [1,2,3,4,5,6,7])) #[3,2,4,1]
print("9. Fungsi MakeIntersect_H2:")
print(MakeIntersect_H2([1,2,3], [2,3,4])) #[2,3]
print(MakeIntersect_H2([1,2,3], [4,5,6])) #[]
print(MakeIntersect_H2([3,2,4,1], [1,2,3,4,5,6,7])) #[1,2,3,4]
print("=============================================================")
print("10. Fungsi MakeUnion_H1:")
print(MakeUnion_H1([1,2,3], [2,3,4])) #[2,3,4,1]
print(MakeUnion_H1([1,2,3], [4,5,6])) #[4,5,6,3,2,1]
print(MakeUnion_H1([3,2,4,1], [1,2,3,4,5,6,7])) #[1,2,3,4,5,6,7]
print("10. Fungsi MakeUnion_H2:")
print(MakeUnion_H2([1,2,3], [2,3,4])) #[1,2,3,4]
print(MakeUnion_H2([1,2,3], [4,5,6])) #[1,2,3,4,5,6]
print(MakeUnion_H2([3,2,4,1], [1,2,3,4,5,6,7])) #[3,2,4,1,7,6,5]
print("=============================================================")
print("11. Fungsi NBIntersect:")
print(NBIntersect([1,2,3], [2,3,4])) #2
print(NBIntersect([1,2,3], [4,5,6])) #0
print(NBIntersect([3,2,4,1], [1,2,3,4,5,6,7])) #4
print("=============================================================")
print("12. Fungsi NBUnion:")
print(NBUnion([1,2,3], [2,3,4])) #4
print(NBUnion([1,2,3], [4,5,6])) #6
print(NBUnion([3,2,4,1], [1,2,3,4,5,6,7])) #7
print("=============================================================")