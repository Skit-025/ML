# ProcessPoolExecutor is a advanced concept so let's read multiprocessing with ProcessPoolExecutor

from concurrent.futures import ProcessPoolExecutor
import time as t

def printNumber(numbers):
    t.sleep(1)
    return f'Number:{numbers}'

numbers=[1,2,3,4,7,8,5,6,]

if __name__=="__main__":
    S_time=t.time()
    with ProcessPoolExecutor(max_workers=2) as executor:
        results=executor.map(printNumber,numbers)

    for result in results:
        print(result)
    time_f=t.time()
    print(f'Execution time was:{time_f-S_time}')

# | Aspect | ThreadPoolExecutor | ProcessPoolExecutor |
# | --- | --- | --- |
# | **Concurrency type** | Threads (share memory, limited by GIL) | Processes (separate memory, bypass GIL) |
# | **Best for** | I/O-bound tasks (network calls, file I/O, waiting) | CPU-bound tasks (heavy computation, math, ML training) |
# | **Overhead** | Low (threads are lightweight) | Higher (processes need separate memory space) |
# | **Data sharing** | Easy (shared memory, variables accessible) | Harder (need IPC: queues, pipes, serialization) |
# | **Safety** | Threads can interfere with each other | Processes are isolated, safer for heavy work |