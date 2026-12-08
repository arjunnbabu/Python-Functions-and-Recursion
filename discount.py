def discount_price(price, discount=10):
    result = price - (price * discount / 100)
    return result

print(discount_price(1000))
print(discount_price(1000, 25))
print(discount_price(discount=50, price=800))