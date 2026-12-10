
fixed_costs = float(input("Enter the fixed costs: "))
price = float(input("Enter the price per unit: "))
cost = float(input("Enter the cost per unit: "))


break_even = fixed_costs / (price - cost)


print(f"Break-even point: {break_even:.2f} units")
