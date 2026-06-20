import math as m
import sys as s
import time
from concurrent.futures import ProcessPoolExecutor as pp
s.set_int_max_str_digits(10000000)
nums=[1000,2000,3000,50000,50000,70000,100000,100000]
def fetch(n):
    print(f"Computing factorial of the number {n}")
    result=m.factorial(n)
    print(f'Factorial of number{n} is:{result}')
    return result

if __name__=='__main__':
    s_time=time.time()
    with pp(max_workers=4) as pool:
        results=pool.map(fetch,nums)
    e_time=time.time()

    print(f'Results:{results}')
    print(f"Execution time was:{e_time-s_time}")


# Different approach

import math as m
import sys as s
import time
import multiprocessing
s.set_int_max_str_digits(10000000)
nums=[1000,2000,3000,50000,50000,70000,100000,100000]
def fetch(n):
    print(f"Computing factorial of the number {n}")
    result=m.factorial(n)
    print(f'Factorial of number{n} is:{result}')
    return result

if __name__=='__main__':
    s_time=time.time()
    with multiprocessing.Pool() as pool:
        results=pool.map(fetch,nums)
    e_time=time.time()

    print(f'Results:{results}')
    print(f"Execution time was:{e_time-s_time}")

    

