# FUNGSI VARIABEL
# def varu(x1,y1) :
#     return x1,y1
# def varv(x2,y2) :
#     return x2,y2


#FUNGSI VARIABEL R2
def FU2(x,y) :
    return x, x+y, x-y
def FUPLUSFV2(x1,y1,x2,y2):
    return x1+x2, x1+x2+y1+y2, x1+x2-y1-y2
def FUMULK2(k,x,y):
    fx = FU2(x,y)
    return k*fx[0],k*fx[1],k*fx[2]

#FUNGSI aditifitas dan homogenitas R2
def isLinier2(k,x1,y1,x2,y2)  :
    if FU2(x1+x2,y1+y2) == FUPLUSFV2(x1,y1,x2,y2) and FU2(k*x1, k*y1) == FUMULK2(k,x1,y1):
        return True
    else :
        return False

#FUNGSI VARIABEL R3
def FU3(x,y,z):
    return ((3*x) + (y*z), (2*x) - z)
def FUMULK3(k,x,y,z):
    return (FU3(k*x,k*y,k*z),(k*FU3(x,y,z)[0],k*FU3(x,y,z)[1]))

#FUNGSI aditifitas dan homogenitas R2
def isLinier3(k,x1,y1,z1,x2,y2,z2)  :
    if FU3(x1+x2,y1+y2,z1+z2) == (FU3(x1,y1,z1)[0]+FU3(x2,y2,z2)[1], FU3(x1,y1,z1)[0]+FU3(x2,y2,z2)[1]) and FU3(k*x1, k*y1, k*z1) == FUMULK3(k,x1,y1,z1):
        return True
    else :
        return False
    
print(isLinier2(4,3,2,1,2)) # True
print(isLinier2(2,2,3,4,5)) # True
print(isLinier3(2,2,2,2,3,3,3)) # False
print(isLinier3(3,1,2,3,4,5,6)) # False
print(isLinier3(2, 5, 0, 0, 10, 3, 4)) # True