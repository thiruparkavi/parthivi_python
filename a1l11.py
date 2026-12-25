for i in range(1,10):
    for j in range(i):
        print("*", end="")
    print()


print("*Inverted star pattern*") 
for i in range(6,1,-1):
    for j in range(i,1,-1):
        print("*", end="")
    print()
