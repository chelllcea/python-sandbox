import math

x = float(input("x value: "))
iterations = int(input("number of iterations: "))
counter = 0

for n in range(iterations):
    counter += (((-1)**n)/((2*n)+1))*(x**((2*n)+1))

## we define a counter to add for a number of iterations from 0, with a defined x so that we can return an integer.

print(counter)
percentError = (((abs(counter - math.atan(x))))/((math.atan(x))))*100
print("error percent: ", percentError, "%")
