def tampilkan_menu():
    print("\n-=-=-=-=-=- Buku Kontak -=-=-=-=-")
    print("M E N U : ")
    print("1. Tampilkan Semua Kontak")
    print("2. Tambah Kontak Baru")
    print("3. Cari Kontak")
    print("4. Hapus Kontak")
    print("5. Keluar")

    print("-=-=-=-=-=- By Joooo -=-=-=-=-=-")

def tampilkan_kontak(daftar_kontak) :
    print("\n-=-=- Daftar Kontak Anda -=-=-")
    if not daftar_kontak :
        print("Kontaknya Kosong Kayak Hatinya :( ")
    else :
        for item_kontak in daftar_kontak :
            Nama = item_kontak["Nama"] 
            Nomor = item_kontak["Nomor"]
            print(f"- Nama : {Nama} || Nomor : {Nomor}")

def tambahkan_kontak(daftar_kontak):
    print("\n -=-=- Tambahkan Kontak Baru -=-=-")
    Nama = input("Masukkan Nama : ")
    Nomor = input("Masukkan Nomor HP : ")
    if Nomor.isdigit() :
        print("Kontak Baru!! Berhasil Tersimpan!!")
        kontak_baru = {"Nama": Nama, "Nomor": Nomor}
        daftar_kontak.append(kontak_baru)
    else :
        print("\n ERROR :( Mohon Kembali ke nomor 2 untuk memasukkan dengan Nomor yang benar")

def hapus_kontak(daftar_kontak) :
    if not daftar_kontak :
        print("\n Maaf Daftar Kontak masih Kosong, Tidak ada yang bisa dihapus :( ")
        input("Tekan Enter untuk kembali ke Home")
        return
    else : 
        print("\n--- Pilih Kontak yang Akan Dihapus ---")
        for index, kontak in enumerate(daftar_kontak) :
        # enumerate digunakan untuk mendapatkan nomor urut (index) dan itemnya sekaligus.
        # Kita tambah 1 agar nomor urutnya dimulai dari 1, bukan 0.
            print(f"{index + 1}. Nama = {kontak['Nama']}, Nomor = {kontak['Nomor']}")
            print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    try : #PALING RIBET
        pilihan_hapus = input("\n Masukkan Nomor Indeks yang mau diHapus / Ketik 'batal' untuk membatalkan Penghapusan Kontak : ")

        if pilihan_hapus == 'batal' :
            print("Okayyy Perintah Batal Menghapus Kontak diterima :) ")
            return
        indeks_hapus = int(pilihan_hapus) - 1
        # Cek apakah nomor yang dimasukkan valid
        if 0 <= indeks_hapus < len(daftar_kontak):
            # Ambil kontak yang akan dihapus untuk konfirmasi ke User :(
            kontak_calon_dihapus = daftar_kontak[indeks_hapus]
            #Keputusan User
            print("\n Kakak yakin akan menghapus Kontak : ")
            print(f"Nama Kontak : {kontak_calon_dihapus['Nama']} || Nomor : {kontak_calon_dihapus['Nomor']} ??")
            konfirmasi = input("Ketik Yakin/Batal : ") 
            if konfirmasi.lower() == 'yakin' :
                daftar_kontak.pop(indeks_hapus) #.pop untuk menghapus langsung satu baris data
                print("\nYayyy Kontak berhasil dihapus!!")
            elif konfirmasi.lower() == 'batal' :
                input("Okay Yayyy Batal ^_^ Tekan Enter untuk Kembali")
            else :
                input("Saya anggap kakak tetap membatalkannya yaaa ^_^ Tekan Enter untuk Kembali")
        else :
            input("\n Nomor Tidak Valid!! Tekan Enter untuk Kembali")
    except ValueError :
        # Menangani jika user memasukkan teks bukan angka
        print("\n[!] Input tidak valid. Harap masukkan Nomor urut.")

    input("Tekan Enter untuk kembali ke menu...")

def cari_kontak(daftar_kontak) :
    if not daftar_kontak : #ngecek kontak kosong / ndak?
        input("Maaf Kak, Kontak Masih Kosong :( Tekan Enter untuk Kembali ")
        return
    kata_kunci = input("Masukkan Kata Kunci Nama Kontak : ")
    hasil_pencarian = []

    for kontak in daftar_kontak :
        if kata_kunci.lower() in kontak["Nama"].lower() :
            hasil_pencarian.append(kontak)
    
    print("\n -=- Hasil Pencarian Kakak: -=-")
    if hasil_pencarian :
        for item_kontak in hasil_pencarian:
            print(f"- Nama : {item_kontak['Nama']} || Nomor: {item_kontak['Nomor']}")
    else :
        print(f"\n |!| Kata Kunci Yang Anda Masukkan Tidak ada Di Daftar Kontak :( ")
    input("Tekan Enter untuk Kembali")

daftar_kontak = []

while True :
    tampilkan_menu()
    menu = input("Pilih Menu-nya Kak (1/2/3/4/5) : ")
    if menu == '1' :
        tampilkan_kontak(daftar_kontak)
        print("-=-=-=-=- By JOOOOOOOO -=-=-=-=-")
        input("Tekan Enter untuk kembali ^_^")
    elif menu == '2' :
        tambahkan_kontak(daftar_kontak)
    elif menu == '3' :
        cari_kontak(daftar_kontak)
    elif menu == '4' :
        hapus_kontak(daftar_kontak)
    elif menu.lower() == '5' :
        print("\nYakinnnn Mau Keluar?? :( ")
        akhir = input("Jawab Iya/Tidak :( ")
        if akhir.lower() == 'iya' :
            print("\nYahhhh Selamay Tinggal Kak~Kontak yang tersimpan akan Hilang seperti masa lalumu :( \n")
            break
        elif akhir.lower() == 'tidak' :
            input("\nYayyyyy, Terimakasiiii, Klik Enter untuk ke Home")
        else :
            print("\nProgram Tidak Paham :(, Saya anggap Kakak mau kembali ke Home Okay ^_^ ")
    else :
        print("\nProgram Tidak paham:( Saya Anggap Kakak mau back ke Home Lagi Yaaa )")