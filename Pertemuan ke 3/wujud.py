# wujud : float -> str
#   {wujud(c) fungsi untuk menentukan wujud benda dari suhu yang dimasukkan, apakah padat,cair, dan uap}
def wujud(c : float) -> str :
    if (c <= 0) :
        return "Es ( Padat )"
    elif (c > 0) and (c < 100) :
        return "Cair"
    else:
        return "Uap"

print(wujud(-5.0)) # Es ( Padat )
print(wujud(50.0)) # Cair
print(wujud(101.0)) # Uap