# Definisi dan Spesifikasi
# factorial : 2 integer -> integer
#   {factorial(n, acc) mengembalikan bilangan  faktorial yang tersimpan di akumulator acc.}
def factorial(n, acc):
    if n == 0:
        return acc
    else :
        return factorial(n-1, n*acc)

# Aplikasi
print(factorial(5,1))