def make_discounter(discount):
    return lambda price: price * (1 - discount)

def apply_discount_to_nested(prices, discount):
    if type(prices) == list:
        return list(map(lambda item: apply_discount_to_nested(item, discount), prices))
    return prices * (1 - discount)

print("========== Q4(a) ==========")
print(make_discounter(0.15)(100))
assert make_discounter(0.15)(100) == 85.0
print("========== Q4(b) ==========")
prices = [100, [50, 30], [200, [80, 120]]]
result = apply_discount_to_nested(prices, 0.1)
print(result)
assert result == [90.0, [45.0, 27.0], [180.0, [72.0, 108.0]]]
assert result is not prices and result[1] is not prices[1]
assert result[2][1] is not prices[2][1]
assert prices == [100, [50, 30], [200, [80, 120]]]
assert apply_discount_to_nested([], 0.2) == []
print("========== Q4(c): both named functions in one statement ==========")
discounted_prices = (lambda apply_20_off: apply_discount_to_nested([200, [100, 300]], 1 - apply_20_off(1)))(make_discounter(0.2))
print(discounted_prices)
assert discounted_prices == [160.0, [80.0, 240.0]]
