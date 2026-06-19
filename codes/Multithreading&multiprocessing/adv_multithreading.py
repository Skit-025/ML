# ThreadPoolExecutor is a advanced concept so let's read multithreading with ThreadPoolExecutor

from concurrent.futures import ThreadPoolExecutor
import time as t

def printNumber(n):
    t.sleep(1)
    return f'Square of {n}:{n*n}'

numbers=[1,2,3,4,7,8,5,6,]

time=t.time()
with ThreadPoolExecutor(max_workers=8) as executor:
    results=executor.map(printNumber,numbers)

for result in results:
    print(result)
time_f=t.time()
print(f'Execution time was:{time_f-time}')