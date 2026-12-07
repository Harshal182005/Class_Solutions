import threading
import time

# def task1():
#     for i in range(5):
#         print("Task 1:", i)
#         time.sleep(1)

# def task2():
#     for i in range(5):
#         print("Task 2:", i)
#         time.sleep(1)

# t1 = threading.Thread(target=task1)
# t2 = threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("All tasks completed")

# -------------------------------------------------


import threading

class MyThread():

    def run(self):
        for i in range(5):
            print("Hello", i)

t1 = threading.Thread(target=MyThread().run)
t2 = threading.Thread(target=MyThread().run)

t1.start()
t2.start()

t1.join()
t2.join()

print("Program completed")