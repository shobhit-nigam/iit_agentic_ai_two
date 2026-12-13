def display_powers(power_x):
    print(power_x)

display_powers("hammer")

def display_powers(*powers):
    for p in powers:
        print(p)

display_powers("hammer", "strength", "speed")