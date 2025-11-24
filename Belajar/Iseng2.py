# Mesin ini butuh satu bahan, yaitu 'buah'
def buat_jus(buah):
    print(f"Mesin sedang membuat jus dari buah {buah}...")
    print("Jus selesai dibuat!")

# Beri bahan "Apel" saat menyalakan mesin
buat_jus("Apel")

# Beri bahan "Mangga"
buat_jus("Mangga")

# Mesin ini akan MENGEMBALIKAN hasil penjumlahan
def jumlahkan(angka1, angka2):
    hasil = angka1 + angka2
    return hasil # "Keluarkan hasil ini dari mesin!"

# Panggil mesin dan simpan hasilnya di variabel 'total'
total = jumlahkan(10, 5)

print(f"Hasil dari mesin penjumlahan adalah: {total}")
print(f"Jika dikali dua, hasilnya adalah: {total * 2}") # Kita bisa olah lagi hasilnya  