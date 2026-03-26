

customer_name = input("Enter customer name: ")

subtotal = 0.0
item_count = 0

while True:
    item_name = input("Enter item name (or 'done' to finish): ")
    
    if item_name.lower() == "done":
        break
    
    price = float(input("Enter price: "))
    
    subtotal += price
    item_count += 1

print(f"Customer : {customer_name.upper()}")
print(f"Items : {item_count}")
print(f"Subtotal : {subtotal} KZT")


hour = int(input("Enter current hour (0-23): "))

print("-" * 30)

if 6 <= hour < 12:
    discount_rate = 0.10
    label = "Morning discount"
elif 12 <= hour < 17:
    discount_rate = 0.0
    label = "No discount"
elif 17 <= hour < 22:
    discount_rate = 0.05
    label = "Evening discount"
else:
    print("Time period : Closed")
    print("Cafe is closed. No billing available.")
    exit()

discount = subtotal * discount_rate
after_discount = subtotal - discount
tip = after_discount * 0.10
total = after_discount + tip

print(f"Time period : {label}")
print(f"Discount : {discount} KZT")
print(f"Tip (10%) : {tip} KZT")
print(f"Total : {total} KZT")
print("-" * 30)


print(f"Name uppercase : {customer_name.upper()}")
print(f"Name lowercase : {customer_name.lower()}")
print(f"Name length : {len(customer_name)}")

if customer_name[0].upper() == 'A' or customer_name[0].upper() == 'S':
    print("VIP customer")
else:
    print("Regular customer")