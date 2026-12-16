quantity = int(input("Number of bottles sold? "))
price = float(input("Price per bottle? "))
expenses = float(input("Business expenses? "))
revenue = quantity * price
profit = revenue - expenses
print("Revenue:", revenue)
print("Profit:", profit)
