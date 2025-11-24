import random

print("--- PROGRAM CEK TRANSFORMASI LINIER ---")
print("Gunakan variabel 'x' dan 'y'. Contoh: 2*x + y")
print("Ketik 'stop' jika sudah selesai memasukkan rumus.\n")

#1. Input rumus dari pengguna di terminal :>
rumus_list = []
while True:
    # Input rumus satu per satu
    isi = input(f"Masukkan rumus baris ke-{len(rumus_list)+1}: ")
    if isi.lower() == 'stop': 
        break
    rumus_list.append(isi)

# 2. Fungsi Transformasi (Mengubah rumus teks jadi angka)
def T(x, y):
    hasil_vektor = []
    for rumus in rumus_list:
        nilai = eval(rumus)
        hasil_vektor.append(round(nilai, 5)) 
    return hasil_vektor

# 3. Proses Pengecekan (Looping 10 kali)
is_linear = True

for i in range(10):
    x1, y1 = random.randint(-10, 10), random.randint(-10, 10)
    x2, y2 = random.randint(-10, 10), random.randint(-10, 10)
    k = random.randint(-5, 5)

    # --- CEK SYARAT 1: PENJUMLAHAN ---
    # Rumus: T(u + v) == T(u) + T(v)
    
    # Hitung Kiri: Masukkan hasil penjumlahan koordinat
    kiri = T(x1 + x2, y1 + y2) 
    
    # Hitung Kanan: Hitung terpisah lalu jumlahkan manual list-nya
    hasil_u = T(x1, y1)
    hasil_v = T(x2, y2)
    kanan = [hasil_u[j] + hasil_v[j] for j in range(len(hasil_u))]

    if kiri != kanan:
        is_linear = False
        break

# --- CEK SYARAT 2: PERKALIAN SKALAR ---
# Rumus: T(k * u) == k * T(u)
    
    kiri_homogen = T(k * x1, k * y1)
    kanan_homogen = [k * val for val in hasil_u]

    if kiri_homogen != kanan_homogen:
        is_linear = False
        break

# 4. Hasil Akhir
print("\n========================")
print(f"APAKAH LINIER? -> {is_linear}")
print("========================")