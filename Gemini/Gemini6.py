nama_siswa = ["Budi", "Siti", "Eka", "Joko", "Asep"]

print("============================================")
print("                  BAGIAN A                  ")
print("============================================")
nama_siswa.sort()

print(f"Nama Siwa yang Sudah Di Urutkan = {nama_siswa}")

print("============================================")
print("                  BAGIAN B                  ")
print("============================================")
nama_siswa.sort(reverse=True)

print(f"Nama Siwa yang Terbalik = {nama_siswa}")

print("============================================")
print("                  BAGIAN C                  ")
print("============================================")
sort_palsu = sorted(nama_siswa)

print(f"Nama Siwa yang Asli = {nama_siswa}")
print(f"Nama yang sudah Urut = {sort_palsu}")