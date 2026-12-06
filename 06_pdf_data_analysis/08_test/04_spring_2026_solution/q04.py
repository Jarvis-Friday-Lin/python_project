def make_discounter(discount):
    return lambda price: price * (1 - discount)

def apply_discount_to_nested(prices, discount):
    if type(prices) == list:
        # map(function, iterable)：对当前层每个元素递归；list 重建当前层。
        return list(map(lambda item: apply_discount_to_nested(item, discount), prices))
    return prices * (1 - discount)

def main():
    print('\n'+'='*16+' Q4(a) '+'='*16)
    apply_15_off = make_discounter(0.15)
    print(apply_15_off(100))
    assert apply_15_off(100) == 85.0
    print('\n'+'='*16+' Q4(b) '+'='*16)
    prices = [100, [50,30], [200,[80,120]]]
    result = apply_discount_to_nested(prices, 0.1)
    print(result)
    assert result == [90.0,[45.0,27.0],[180.0,[72.0,108.0]]]
    assert result is not prices and result[1] is not prices[1]
    assert prices == [100,[50,30],[200,[80,120]]]
    print('\n'+'='*16+' Q4(c) 官方允许的单语句 '+'='*16)
    discounted_prices = (lambda: apply_discount_to_nested([200,[100,300]],0.2))()
    print(discounted_prices)
    assert discounted_prices == [160.0,[80.0,240.0]]

if __name__ == '__main__':
    main()
