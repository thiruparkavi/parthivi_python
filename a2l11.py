def fib_series(nterms):
    n1,n2 = 0, 1
    count = 0
    while count < nterms:
        print(n1)
        nth = n1 + n2
        n1 = n2
        n2 = nth
        count +=1

nterms = int(input("enter the number of terms"))
if nterms <= 0:
    print("plz enter a positive number")
else:
    print("fibnoacci sequence:")
    fib_series(nterms)
