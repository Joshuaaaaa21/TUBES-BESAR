# Nama File: aljabar.py
# Nama / NIM: Joshua Briliant Suryana / 24060125120048
# Tanggal: 16 September 2025

def Aljabar(a,b,c):
    if a == 0 or ((b*b) - (4*a*c)) < 0:
        return int(-999)
    if abs(((- b) + (((b*b) - (4*a*c))**0.5))/(2*a)) >= abs(((- b) - (((b*b) - (4*a*c))**0.5))/(2*a)):
        if abs(((- b) + (((b*b) - (4*a*c))**0.5))/(2*a)) == 0:
            return (int(-999))
        return round(abs(((- b) - (((b*b) - (4*a*c))**0.5))/(2*a))/abs(((- b) + (((b*b) - (4*a*c))**0.5))/(2*a)), 5)
    else:
        if abs(((- b) - (((b*b) - (4*a*c))**0.5))/(2*a)) == 0:
            return (int(-999))
        return round(abs(((- b) + (((b*b) - (4*a*c))**0.5))/(2*a))/abs(((- b) - (((b*b) - (4*a*c))**0.5))/(2*a)), 5)

#JANGAN DIUBAH!
print(eval(input()))