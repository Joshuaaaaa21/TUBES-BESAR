# Nama File: SearchJadwal.py
# Nama / NIM: Joshua Briliant Suryana / 24060125120048
# Tanggal: 21 September 2025

def SearchJadwal(hari, awal, akhir):
    if hari == "sen":
        return senin(awal, akhir)
    elif hari == "sel":
        return selasa(awal, akhir)
    elif hari == "rab":
        return rabu(awal, akhir)
    elif hari == "kam":
        return kamis(awal, akhir)
    elif hari == "jum":
        return jumat(awal, akhir)
    else:
        return "Tidak ada"

def senin(awal, akhir):
    if awal < 15 and akhir > 13:
        return "Dasar Pemrograman"
    else:
        return "Tidak ada"

def selasa(awal, akhir):
    if awal < 15 and akhir > 13:
        return "Aljabar Linier"
    else:
        return "Tidak ada"

def rabu(awal, akhir):
    if awal < 10 and akhir > 7:
        if awal < 16 and akhir > 15:
            return "Dasar Sistem & Bahasa Inggris I"
        else:
            return "Dasar Sistem"
    elif awal < 16 and akhir > 15:
        return "Bahasa Inggris I"
    else:
        return "Tidak ada"

def kamis(awal, akhir):
    if awal < 9 and akhir > 7:
        if awal < 15 and akhir > 13:
            return "Pancasila & Matematika I"
        else:
            return "Pancasila"
    elif awal < 15 and akhir > 13:
        return "Matematika I"
    else:
        return "Tidak ada"

def jumat(awal, akhir):
    if awal < 9 and akhir > 7:
        if awal < 16 and akhir > 13:
            return "Bahasa Indonesia & Struktur Diskrit"
        else:
            return "Bahasa Indonesia"
    elif awal < 16 and akhir > 13:
        return "Struktur Diskrit"
    else:
        return "Tidak ada"


#JANGAN DIUBAH!
print(eval(input()))