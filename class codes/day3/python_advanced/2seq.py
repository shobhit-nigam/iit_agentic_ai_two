import time 

def prepare_order (customer) : 
    print(f"Preparing order for {customer}")
    time.sleep(2)
    print(f"order ready for {customer}") 
    print("----------------")

prepare_order("Tashfin")
prepare_order("Nikunj")
prepare_order("Saroj")