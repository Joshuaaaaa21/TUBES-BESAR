##Konversi Suhu Fahrenheit & Kelvin

print("=========================")
print("\n ~    Konversi Suhu    ~ \n")
print("=========================")

fahren = float(input("Masukan Suhu Fahrenheit = "))

hasil1 = float((5 / 9 * (fahren-32)) + 273)
print("Suhu Dalam Kelvin Adalah = ", hasil1)
print("=============================")

kelvin = float(input("Masukan Suhu Kelvin = "))
hasil2 = float((kelvin-273) * 9 / 5 + 32)
print("Suhu Dalam Fahrenheitnya Adalah = ", hasil2)
