def elemen(a) :
    if type(a) != list :
        return True
    else :
        return False
def IsEmpty(S) -> bool:
    if S == [] :
        return True
    else :
        return False
def FirstList(S) -> list :
    if IsEmpty(S) :
        return []
    else:
        return S[0]
def TailList(S) -> list :
    if IsEmpty(S) :
        return []
    else :
        return S[1:]
def IsAtom(S) -> bool :
    if IsEmpty(S):
        return False
    else:
        if elemen(FirstList(S)) :
            return True
        else:
            return False
    
print(IsAtom([3,4,[2,5]]))
print(IsAtom([[1,2],2,3]))
print(TailList([2,3,[4,5],22]))