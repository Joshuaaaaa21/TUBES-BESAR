import math

def LuasPersegiPanjang(panjang, lebar) :
    LuasPP = panjang*lebar
    return LuasPP

HasilLuasPP = LuasPersegiPanjang(10,5)
print(f"Luas Persegi Panjang adalah = {HasilLuasPP}")

def LuasLingkaran(jari_jari) :
    LuasL = math.pi * jari_jari * jari_jari
    return LuasL

HasilLuasL = LuasLingkaran(10)
print(f"Luas Lingkaran adalah = {HasilLuasL}")