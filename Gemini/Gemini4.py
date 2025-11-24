# 1. Buat list kosong
belanjaan = []

# 2. Sapa pengguna dan minta 3 input
print("Selamat datang! Silakan masukkan 3 barang untuk daftar belanja Anda.")
barang1 = input("Masukkan barang ke-1: ")
barang2 = input("Masukkan barang ke-2: ")
barang3 = input("Masukkan barang ke-3: ")

# 3. Tambahkan setiap barang ke dalam list
#    (Gunakan .append() di sini)
belanjaan.append(barang1)
belanjaan.append(barang2)
belanjaan.append(barang3)

# 4. Cetak kalimat konfirmasi
#    (Gunakan f-string dan akses indeks seperti belanjaan[0] dan belanjaan[-1])
print(f"Barang Belanja Anda yang pertama adalah, {belanjaan[0]} dan barang belanjaan yang terakhir adalah, {belanjaan[-1]}")


# 5. Tampilkan seluruh daftar menggunakan for loop
print("\n--- Daftar Belanjaan Anda ---")
#    (Buat for loop di sini untuk mencetak setiap item)
for barang in belanjaan:
    print(f"- {barang}")