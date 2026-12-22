inventory = {
    "Laptop": 15,
    "Mouse": 6,
    "Keyboard": 12,
    "Monitor": 4,
    "USB Cable": 9
}

print("Products with stock below 10:")
for product, stock in inventory.items():
    if stock < 10:
        print(f"{product}: {stock}")

total_stock = sum(inventory.values())
print(f"Total stock: {total_stock}")
