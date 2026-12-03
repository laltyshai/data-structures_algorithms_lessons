from random import randint

ar =[randint(1,10) for _ in range(10)]
ar.sort()
import math

def jump(ar, x ):
    a=0
    jump = int(math.sqrt(len(ar)))
    for i in range(0,len(ar),jump):
        if ar[i]==x:
            return i
        elif ar[i]> x:
            for j in range(a, i):
                if ar[j] ==x:
                    return j
            return None
        else:
            a=i+1
    for j in range(a, len(ar)):
            if ar[j] == x:
                return j
    return None
import time

start = time.time()

print(ar)
print(jump(ar, 7))


time.sleep(1)
end = time.time()
print(f"Total runtime of the program is {end - start} seconds")
