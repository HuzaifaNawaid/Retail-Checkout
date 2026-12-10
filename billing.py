import json
import os

PRODUCTS = {
    "T-shirt": 1350,
    "Pants": 1200,
    "TV": 10000,
    "Mobile": 30000,
    "Cold Drink": 150
}


def calculate_bill(cart, registered):
    subtotal = 0
    quantity = 0

    for product in cart:
        subtotal += PRODUCTS[product] * cart[product] # price * quantity
        quantity += cart[product]

    if quantity >= 5 and registered:
        discount = 15
    elif registered:
        discount = 5
    elif quantity >= 5:
        discount = 10
    else:
        discount = 0

    discount_amt = round(subtotal * discount / 100, 2)
    total = round(subtotal - discount_amt, 2)

    return subtotal, discount_amt, total


def main():
    bills = []

    if os.path.exists("bills.json"):
        with open("bills.json", "r") as file:
            try:
                bills = json.load(file)
            except json.JSONDecodeError:
                bills = []

    while True:
        print("\n--- Retail Checkout System ---")
        print("1. New Bill")
        print("2. Bill History")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            cart = {}

            try:
                for product in PRODUCTS:
                    print(product, "- Rs.", PRODUCTS[product])
                    qty = int(input("Enter quantity: "))

                    if qty < 0:
                        raise ValueError

                    if qty > 0:
                        cart[product] = qty

            except ValueError:
                print("Invalid quantity!")
                continue

            if not cart:
                print("Cart is empty!")
                continue

            member = input("Registered member (y/n): ")
            registered = member.lower() == "y"

            subtotal, discount, total = calculate_bill(
                cart, registered
            )

            print("\n--- Customer Bill ---")
            print("Subtotal: Rs.", subtotal)
            print("Discount: Rs.", discount)
            print("Final Total: Rs.", total)

            confirm = input("Complete bill (y/n): ")

            if confirm.lower() == "y":
                bill = {
                    "id": len(bills) + 1,
                    "products": cart,
                    "member": registered,
                    "subtotal": subtotal,
                    "discount": discount,
                    "total": total
                }

                bills.append(bill)

                with open("bills.json", "w") as file:
                    json.dump(bills, file, indent=4)

                print("Bill saved successfully!")

        elif choice == "2":
            if len(bills) == 0:
                print("No previous bills.")
            else:
                for bill in bills:
                    print(bill)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()