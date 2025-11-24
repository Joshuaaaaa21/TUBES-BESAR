belanjaan = []
kantung_saya = ["Apel", "Jeruk", "Manggis"]

print("Silahkan Masukkan Buah yang anda beli = ")
buah1 = input("Masukkan Buah 1 = ")
buah2 = input("Masukkan Buah 2 = ")

kantung_saya.append(buah1)
kantung_saya.append(buah2)
belanjaan.extend(kantung_saya)

print("\n --- List Buah Yang Anda Beli ---")
for kantung_saya in belanjaan :
    print(f"- {kantung_saya}")