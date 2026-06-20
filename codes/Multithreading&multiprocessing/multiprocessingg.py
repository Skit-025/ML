# Multiprocessing
# Cpu bound tasks that are heavy for cpu
# Parallel processing or execution in multiple cores of the cpu

import multiprocessing
import time

def square_number():
    for i in range(5):
        time.sleep(1)
        print(f'Number:{i*i}')


def cube_number():
    for i in range(5):
        time.sleep(1)
        print(f'Number:{i*i*i}')

if __name__=='__main__':

    p1=multiprocessing.Process(target=square_number)
    p2=multiprocessing.Process(target=cube_number)

    t=time.time()
    # Start execution
    p1.start()
    p2.start()

    # join to main thread
    p1.join()
    p2.join()

    ft=time.time()

    print(f"Execution time:{ft-t}")