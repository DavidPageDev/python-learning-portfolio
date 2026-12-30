try:
    quantity = int(input("quantity"))
    price = float(input("price"))
    revenue = quantity * price
    print("Revenue:", revenue)
except ValueError:
    print("Invalid input")
