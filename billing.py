PRODUCTS = {
    'T-shirt': 1350,
    'Pants': 1200,
    'TV': 10000,
    'Mobile': 30000,
    'Cold Drink': 150
}


def calculate_bill(cart, registered):
    quantity = sum(cart.values())
    subtotal = sum(PRODUCTS[p] * q for p, q in cart.items())
    discount = 0
    if quantity >= 5:
        discount += 10
    if registered:
        discount += 5
    discount_amt = round(subtotal * discount / 100, 2)
    return subtotal, discount_amt, round(subtotal - discount_amt, 2)


def main():
    import json
    from pathlib import Path
    file = Path(__file__).with_name('bills.json')
    bills = json.loads(file.read_text()) if file.exists() else []
    while True:
        choice = input('\n1. New bill  2. Bill history  3. Exit: ')
        if choice == '3':
            break
        if choice == '2':
            for bill in bills:
                print(bill)
            if not bills:
                print('No bills yet.')
        elif choice == '1':
            cart = {}
            try:
                for product, price in PRODUCTS.items():
                    qty = int(input(f'{product} (Rs. {price}) quantity: '))
                    if qty < 0:
                        raise ValueError
                    if qty:
                        cart[product] = qty
            except ValueError:
                print('Enter non-negative whole numbers.')
                continue
            if not cart:
                print('Cart is empty.')
                continue
            registered = input('Registered member (y/n)? ').lower() == 'y'
            subtotal, discount, total = calculate_bill(cart, registered)
            print(f'Subtotal: Rs. {subtotal}\nDiscount: Rs. {discount}\nFinal total: Rs. {total}')
            if input('Complete bill (y/n)? ').lower() == 'y':
                bills.append({'id': len(bills)+1, 'products': cart, 'member': registered,
                              'subtotal': subtotal, 'discount': discount, 'total': total})
                file.write_text(json.dumps(bills, indent=2))
                print('Bill saved.')


if __name__ == '__main__':
    main()
