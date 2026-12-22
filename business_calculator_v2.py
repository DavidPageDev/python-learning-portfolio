# Business Calculator V2
# David Page — guided Python Day 7 practice

def calculate_revenue(price, quantity):
    return price * quantity

def calculate_profit(revenue, expenses):
    return revenue - expenses

revenue = calculate_revenue(20, 100)
profit = calculate_profit(revenue, 650)

print("Revenue:", revenue)
print("Profit:", profit)
