total = 0
print("=== Coffee Shop Order System ===")

while True:
    a = input("Enter drink size(small, medium, or large): ")
    if a == "small": 
        print("Price: $3.50")
        total += 3.50
        print(f"Current total: ${total}")
    elif a == "medium":
        print("Price: $4.50")
        total += 4.50
        print(f"Current total: ${total}")
    elif a == "large":
        print("Price: $5.50")
        total += 5.50
        print(f"Current total: ${total}")
    elif a == "done":
        break
    else:
        print("Error")

print("=== Order Summary ===")
print(f"Subtotal: ${total}")
if total >= 20.00:
    print("Loyalty Discount: -$3.00")
    print("Final Total: $",total-3.00)
else:
    print(f"Final Total: ${total}")

