def max2(a: int, b: int)-> int:
    if a> b:
        return a
    else:
        return b
def min2(a: int, b: int)-> int:
    if a < b:
        return a
    else:
        return b
def max4(i: int, j: int, k: int, l: int)-> int:
    return max2(max2(i,j), max2(k,l))
def min4(i: int, j: int, k: int, l: int)-> int:
    return min2(min2(i,j), min2(k,l))

def MO(u: int, v:int, w:int, x: int) -> float:
    return (u + v + w + x - min4(u,v,w,x) - max4(u,v,w,x))//2

print (MO(8,12,10,20))
print (MO(5,10,15,20))
print (MO(10,18,25,35))
