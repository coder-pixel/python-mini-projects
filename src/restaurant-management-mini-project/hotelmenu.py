from data.data import menu

# Greet
print("Welcome to Python Restaurant")
print("Pizza: ₹40\nPasta: ₹50\nBurger: ₹60\nSalad: ₹70\nCoffee: ₹80")

order_total = 0

continue_ordering = True

while continue_ordering:
    item = input("Please enter the item you want to order: ")
    lowercase_item = item.lower()
    if lowercase_item in menu:
        order_total += menu[lowercase_item]
    else:
        print("Item not available on the menu!!")

    continue_order = input("Do you want to order more?")
    if (
        continue_order == "yes"
        or continue_order == "y"
        or continue_order == "Yes"
        or continue_order == "Y"
        or continue_order == "YES"
    ):
        continue
    else:
        continue_ordering = False
        print(f"Your order total: {order_total}")
