import time

import threading

def calc_square(numbers):
    print("Calculating squares...")
    for n in numbers:
        time.sleep(0.2)
        print(f"Square of {n} is {n * n}")  

def calc_cube(numbers):
    print("Calculating cubes...")
    for n in numbers:
        time.sleep(0.2)
        print(f"Cube of {n} is {n * n * n}")


arr = [2,3,4,5]
t= time.time()

t1= threading.Thread(target=calc_square,args=(arr,))
t2= threading.Thread(target=calc_cube,args=(arr,))

t1.start()
t2.start()

t1.join()
t2.join()

print("Done in:", time.time()-t)
print("Finished all calculations.")