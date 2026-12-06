
cart = []

while True:
    print("\n===== SHOPPING CART =====")
    print("1. Add Item")
    print("2. View Cart")
    print("3. Remove Item")
    print("4. Update Quantity")
    print("5. Search Item")
    print("6. Clear Cart")
    print("7. Generate Bill")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter item name: ")
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price of one item: "))

        cart.append({
            "name": name,
            "quantity": quantity,
            "price": price
        })

        print(name, "added to cart!")

    elif choice == "2":
        if len(cart) == 0:
            print("Cart is empty!")
        else:
            print("\nYour Cart:")
            for item in cart:
                print(
                    item["name"],
                    "x", item["quantity"],
                    "= Rs.", item["quantity"] * item["price"]
                )

    elif choice == "3":
        if len(cart) == 0:
            print("Cart is empty!")
        else:
            print("\nItems in Cart:")
            for item in cart:
                print("-", item["name"])

            remove_name = input("Enter item name to remove: ")
            found = False

            for item in cart:
                if item["name"].lower() == remove_name.lower():
                    cart.remove(item)
                    print(remove_name, "removed from cart!")
                    found = True
                    break

            if not found:
                print("Item not found!")

    elif choice == "4":
        if len(cart) == 0:
            print("Cart is empty!")
        else:
            item_name = input("Enter item name to update quantity: ")
            found = False

            for item in cart:
                if item["name"].lower() == item_name.lower():
                    print("Current Quantity:", item["quantity"])

                    new_quantity = int(input("Enter new quantity: "))

                    if new_quantity > 0:
                        item["quantity"] = new_quantity
                        print("Quantity updated successfully!")
                    else:
                        print("Quantity must be greater than zero!")

                    found = True
                    break

            if not found:
                print("Item not found!")

    elif choice == "5":
        if len(cart) == 0:
            print("Cart is empty!")
        else:
            search_name = input("Enter item name to search: ")
            found = False

            for item in cart:
                if item["name"].lower() == search_name.lower():
                    print("\nItem Found!")
                    print("Item Name:", item["name"])
                    print("Quantity:", item["quantity"])
                    print("Price:", item["price"])
                    print("Total Price:", item["quantity"] * item["price"])
                    found = True
                    break

            if not found:
                print("Item not found in cart!")

    elif choice == "6":
        if len(cart) == 0:
            print("Cart is already empty!")
        else:
            confirm = input("Are you sure you want to clear the cart? (yes/no): ")

            if confirm.lower() == "yes":
                cart.clear()
                print("All items removed from cart!")
            elif confirm.lower() == "no":
                print("Clear cart cancelled!")
            else:
                print("Invalid choice!")

    elif choice =="7":
        
        if len(cart) == 0:
            print("Cart is empty! Cannot generate bill.")
        else:
            print("\n======= FINAL BILL =======")
            total_bill = 0

            for item in cart:
                item_total = item["quantity"] * item["price"]
                total_bill += item_total

                print(
                    item["name"],
                    "x", item["quantity"],
                    "Rs.", item["price"],
                    "=", "Rs.", round(item_total, 2)
                )

            print("----------------------------")
            print("Total Items:", len(cart))
            print("Final Bill: Rs.", round(total_bill, 2))
    elif choice=="8":
        print("Thank you for your our system!")
