
total = float(input("Enter the total for the meal: "))

tip15 = total * 0.15
tip18 = total * 0.18
tip20 = total * 0.20

total15 = total + tip15
total18 = total + tip18
total20 = total + tip20


print()
print("With 15% Tip:")
print("Total:".ljust(16), f"{total:.2f}".rjust(8))
print("Tip:".ljust(16), f"{tip15:.2f}".rjust(8))
print("Total with Tip".ljust(16), f"{total15:.2f}".rjust(8))
print()
print("With 18% Tip:")
print("Total:".ljust(16), f"{total:.2f}".rjust(8))
print("Tip:".ljust(16), f"{tip18:.2f}".rjust(8))
print("Total with Tip".ljust(16), f"{total18:.2f}".rjust(8))
print()
print("With 20% Tip:")
print("Total:".ljust(16), f"{total:.2f}".rjust(8))
print("Tip:".ljust(16), f"{tip20:.2f}".rjust(8))
print("Total with Tip".ljust(16), f"{total20:.2f}".rjust(8))
