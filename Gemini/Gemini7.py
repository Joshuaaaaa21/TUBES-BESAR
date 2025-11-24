tamu_undangan = ["Andi", "Bunga", "Candra", "Dewi", "Fajar"]

print("Selamat Datang di Pesta!")
nama = input("Silahkan Masukan Nama Anda = ")
namaC = nama.capitalize()

if namaC in tamu_undangan :
    print(f"Haii {namaC}, Anda terdaftar di dalam Pesta! Selamat Bersenang senang")
else :
    print(f"Nama anda Tidak Terdaftar di dalam List Tamu Undangan :( )")    