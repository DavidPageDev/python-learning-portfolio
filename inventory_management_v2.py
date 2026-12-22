# Inventory Management System V2
# David Page — guided Python Day 6 practice

inventory = {
    "Beard Oil": 50,
    "Beard Balm": 30,
    "Shampoo": 20
}

# Update quantities
inventory["Beard Oil"] = 75
inventory["Shampoo"] = 40

# Add products
inventory["Beard Brush"] = 25
inventory["Conditioner"] = 15

# Remove discontinued product
del inventory["Shampoo"]

# Display inventory
for product, quantity in inventory.items():
    print(product, quantity)

# Calculate total inventory
total = sum(inventory.values())
print("Total Inventory:", total)
