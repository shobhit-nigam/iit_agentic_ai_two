import time 

def prepare_order (customer) : 
    print(f"Preparing order for {customer}")
    time.sleep(2)
    print(f"order ready for {customer}") 
    print("----------------")

start = time.perf_counter() 

prepare_order("Tashfin")
prepare_order("Nikunj")
prepare_order("Saroj")

end = time.perf_counter() 

print(f"Total time : {end - start:.2f} seconds") 

