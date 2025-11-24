
# segitiga : int -> str
# {segitiga(a,b,c) adalah fungsi yang menentukan segitiga tersebut sama sisi, sama kaki, atau sembarang}

def segitiga(a : int ,b : int ,c : int ) -> str:
    if (a == b == c) :
        return "Segitiga Sama Sisi"
    elif (a == b) or (b == c) or (a == c) :
        return "Segitiga Sama Kaki"
    else:
        return "Segitiga Sembarang"

print(segitiga(-1,1,2)) # Bukan Segitiga
print(segitiga(1,1,1)) # Segitiga Sama Sisi
print(segitiga(3,2,2)) # Segitiga Sama Kaki
print(segitiga(5,3,2)) # Segitiga Sembarang