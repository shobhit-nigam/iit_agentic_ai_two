def display_customer (
        name :str, 
        phone: str | None = None 
        ) -> str :
    if phone is None:
        return f"{name} : Phone number unavailable"

    return f"{name}: {phone}" 

print(display_customer("batman"))
print(display_customer("robin", "567-102-2387"))