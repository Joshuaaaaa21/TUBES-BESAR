def Add(A,B):
    if B==0:
        return A
    elif B>0:
        return Add(A+1,B-1)
    else:
        return Add(A-1,B+1) 
    
print(Add(3,5))
print(Add(3,-5))

print("=========== fib ==========")

def fib(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return fib(n-1)+fib(n-2)

print(fib(4))    
print(fib(5))
print(fib(10))
print(fib(20))