menu = {
    1: {"name": "Burger", "price": 3.00},
    2: {"name": "rice_beef", "price": 1.50},
    3: {"name": "Chips", "price": 1.00},
    4: {"name": "Salad", "price": 0.50},
    5: {"name": "Sadza", "price": 2.00}
}

cart = []

TAX_RATE = 0.15


def show_menu():
    print("\n--- Dela DE Restaurant Menu ---")
    for key, item in menu.items():
        print(f"{key}. {item['name']} - ${item['price']:.2f}")


def add_to_cart():
    show_menu()
    try:
        choice = int(input("Enter item number to add: "))
        if choice in menu:
            cart.append(menu[choice])
            print(f"{menu[choice]['name']} added to cart.")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter a valid number.")


def remove_from_cart():
    if not cart:
        print("Cart is empty.")
        return

    print("\n--- Your Cart ---")
    for i, item in enumerate(cart, start=1):
        print(f"{i}. {item['name']} - ${item['price']:.2f}")

    try:
        choice = int(input("Enter item number to remove: "))
        if 1 <= choice <= len(cart):
            removed = cart.pop(choice - 1)
            print(f"{removed['name']} removed from cart.")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter a valid number.")


def view_cart():
    if not cart:
        print("Cart is empty.")
        return

    print("\n--- Your Cart ---")
    total = 0
    for item in cart:
        print(f"- {item['name']} - ${item['price']:.2f}")
        total += item['price']

    print(f"Subtotal: ${total:.2f}")


def checkout():
    if not cart:
        print("Cart is empty.")
        return

    subtotal = sum(item['price'] for item in cart)
    tax = subtotal * TAX_RATE
    total = subtotal + tax

    print("\n--- Checkout ---")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax (15%): ${tax:.2f}")
    print(f"Total: ${total:.2f}")
    print("Thank you for ordering from Dela DE Restaurant!")

    cart.clear()


def main():
    while True:
        print("\n--- Dela DE Restaurant ---")
        print("1. View Menu")
        print("2. Add to Cart")
        print("3. Remove from Cart")
        print("4. View Cart")
        print("5. Checkout")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            show_menu()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            remove_from_cart()
        elif choice == "4":
            view_cart()
        elif choice == "5":
            checkout()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()