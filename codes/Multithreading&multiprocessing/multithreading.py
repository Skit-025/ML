# Multithreading 
# When to use multithreading 
# I/O bound  tasks: 
# Tasks that spend more time waiting for the I/O operations
# Concurrent execution:When you want to improve the throughput of your application by performing multiple operations concurrently.

import threading
import time

def printNumbers(n):
    for i in range(n):
        print(f'Numbers:{i}')
        time.sleep(2)

        # What can we see is 1 thread is responsible dor the entire task and 
        # printLetters() is waiting while print numbers are executing so
        # We can convert this one thread to two separate threads so 
        # The printLetter() will be executed concurrently let's do that
# So i believe the time will be half of 42 secs lets see
def printLetters():
    for ltr in 'abcdef':
        time.sleep(2)
        print(f'Letters:{ltr}')

# Threading
t1=threading.Thread(target=printNumbers,args=(15,))
t2=threading.Thread(target=printLetters)

t=time.time()
# Instead of calling these functions we can directly do start using thread
# printNumbers(15)
# printLetters()

t1.start()
t2.start()
# After the execution let them join the main thread
t1.join()
t2.join()
ft=time.time()
print(f'Time taken is:{ft-t}')