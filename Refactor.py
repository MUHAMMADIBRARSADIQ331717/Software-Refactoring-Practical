
TAX_RATE = 0.17

def calculate_price_with_tax(unit_price, quantity):
    subtotal = unit_price * quantity
    tax = subtotal * TAX_RATE
    return subtotal + tax


print(calculate_price_with_tax(100, 2))
print(calculate_price_with_tax(0, 5))
print(calculate_price_with_tax(50, 1))
