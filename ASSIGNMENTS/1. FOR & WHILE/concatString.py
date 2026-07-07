crazyNumber = int(input("make yor crazy number "))

for i in range(0, crazyNumber+1):
    superstring = str()
    for j in range(0, i):
        superstring = superstring + str(i)
    print(superstring)
