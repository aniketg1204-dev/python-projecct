# Milk Dairy Application

print("Welcome to Milk Dairy")

name = input("Enter customer name: ")
liters = float(input("Enter milk in liters: "))
price_per_liter = float(input("Enter price per liter: "))

total = liters * price_per_liter

print("\n----- Milk Bill -----")
print("Customer Name:", name)
print("Milk Quantity:", liters, "liters")
print("Price per Liter:", price_per_liter)
print("Total Amount:", total)
