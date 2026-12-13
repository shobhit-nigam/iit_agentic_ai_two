import threading
import time 

def task_a () :
    for i in range(3,0,-1):
        print(f"task_a running, {i} seconds left")
        time.sleep(1)

def task_b () :
    for i in range(6,0,-1):
        print(f"task_b running, {i} seconds left")
        time.sleep(1)

def task_c () :
    for i in range(9,0,-1):
        print(f"task_c running, {i} seconds left")
        time.sleep(1)

task_a()
task_b()
task_c() 
