
# konversi : float, str -> float
#   {konversi(c,s) adalah fungsi mengubah suhu celcius menjadi suhu yang di inputkan, c sebagai celcius, dan s sebagai satuan suhu seperti kelvin 'K', Reamur 'R', dan Fahrenheit'F'}

def konversi(c : float ,s : str) -> float:
    if (s == 'F') :
        return (((9*c)/5) + 32) 
    if (s == 'K') :
        return (c + 273) 
    if (s == 'R') :
        return ((4*c)/5) 
    else:
        return "Maaf Hanya Ada F,K,dan R"

# APLIKASI
print(konversi(30.0, 'F')) #86.0
print(konversi(30.0, 'K')) #303.0
print(konversi(30.0, 'R')) #24.0