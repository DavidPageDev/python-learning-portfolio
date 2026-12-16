quantity = int(input("How many bottles? "))
price = 20
subtotal = quantity * price
if quantity >= 10:
    total = subtotal * 0.80
elif quantity >= 5:
    total = subtotal * 0.90
else:
    total = subtotal
print("Customer total:", total)
