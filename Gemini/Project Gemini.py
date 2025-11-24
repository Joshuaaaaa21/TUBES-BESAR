def tampilkan_menu():
    print("-=-=-=- Aplikasi Kontak Sederhana -=-=-")
    print("M E N U : ")
    print("1. Tampilkan Semua Kontak")
    print("2. Tambah Kontak Baru")
    print("3. Cari Kontak")
    print("4. Keluar")

    print("-=-=-=-=-=- By Shion -=-=-=-=-=-")
    
def tampilkan_kontak(kontak):
    print("\n-=-=- Daftar Kontak Anda -=-=-")
    if not daftar_kontak: # Cek jika listnya kosong
        print("Daftar kontak masih kosong.")
    else:
        for kontak_item in daftar_kontak:
            # Mengakses nilai dari dictionary dengan kunci
            nama = kontak_item["Nama"]
            nomor = kontak_item["Nomor"]
            print(f"- Nama: {nama}, Nomor: {nomor}")
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    lanjut = input("Tekan Enter Untuk Kembali Ke Home")
def tambah_kontak(kontak):
    print("-=-=- Masukkan Nama & Nomor HP -=-=-")
    nama = input("Nama Kontak = ")
    nomor = input("Nomor HP = ")
    kontak_baru = {"Nama": nama, "Nomor": nomor}
    kontak.append(kontak_baru)
    print("Selamat!! Kontak Berhasil di Simpan!!")
    
daftar_kontak = []
    
whlie True :
    tampilkan_menu()
    menu = input("\n Pilih menu (1/2/3/4): ")

    if menu == '1' :
        tampilkan_kontak(daftar_kontak)
    elif menu == '2' :
        tambah_kontak(daftar_kontak)
    elif menu == '3' :
        print("Fitur Sedang Maintenance :( )")
        input("Tekan Enter untuk kembali")
    elif menu == '4' :
        print("Selamat Tinggal ^_^ ")
        break
    else :
        print("Pilihan Anda Tidak Valid")