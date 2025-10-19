import math

n = int(input())

b = math.ceil(math.log(n+1, 2))
power2 = 2** (math.ceil(math.log(b, 2)))

if power2 == 1:
    print("1 bit")

else:
    print(f"{power2} bits")




