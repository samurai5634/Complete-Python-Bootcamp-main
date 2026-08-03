### Multithreading
## When to use Multi Threading
###I/O-bound tasks: Tasks that spend more time waiting for I/O operations (e.g., file operations, network requests).
###  Concurrent execution: When you want to improve the throughput of your application by performing multiple operations concurrently.

import threading
import multiprocessing
import time

def print_numbers():
    for i in range(5):
        time.sleep(2)
        print(f"Number:{i}")

def print_letter():
    for letter in "abcde":
        time.sleep(1.5)
        print(f"Letter: {letter}")


# n = time.time()
# print(n)
# print_numbers()
# print_letter()
# print(time.time() - n)

if __name__ == '__main__':
                
    t3 = multiprocessing.Process(target=print_numbers())
    t4 = multiprocessing.Process(target=print_letter())

    t3.start()
    t4.start()



    # t1=threading.Thread(target=print_numbers)
    # t2=threading.Thread(target=print_letter)

    t=time.time()


    t3.start()
    t4.start()

    # ### Wait for the threads to complete
    t3.join()
    t4.join()

    finished_time=time.time()-t
    print(finished_time)