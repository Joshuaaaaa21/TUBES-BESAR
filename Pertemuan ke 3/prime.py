# Nama File: determine.py
# Nama / NIM: Joshua Brilinat Suryana / 24060125120048
# Tanggal: 19 September 2025

#
def Determine(a) :
    if (a % 2 == 0 or a % 3 == 0 or a % 5 == 0 or a % 7 == 0 or a == 1 or a == 0) and (a != 2 and a != 3 and a != 5 and a !=7) :
        return "Tidak"
    else :
        return "Ya"

#JANGAN DIUBAH!
print(Determine(15))