"""Q4：四个考场函数和给定main；无额外购买成功提示。"""
def print_balance(balance):
    print(f"Your balance is ${balance}")

def print_bag(bag):
    print("Your bag contains:", *bag)  # *展开列表；默认sep为空格，end为换行。

def put_in_bag(bag, item, amount):
    for _ in range(amount):
        bag.append(item)
    return bag

def purchase_item(balance, item, price, amount=1):
    cost = price * amount
    if balance >= cost:
        return balance - cost, item, amount
    return balance, item, 0

def main() -> None:
    balance: int = 500
    bag: list[str] = ["book"]
    print("Welcome to the store!")
    # Print balance
    print_balance(balance)
    # Print bag
    print_bag(bag)
    # Buy a sword
    print("You want to buy a sword.")
    balance, item, amount = purchase_item(balance=balance, item="sword", price=100)
    bag = put_in_bag(bag, item, amount)
    print_bag(bag)
    # Buy 2 health potions
    print("You want to buy 2 health potions.")
    balance, item, amount = purchase_item(balance, "health_potion", 20, amount=2)
    bag = put_in_bag(bag, item, amount)
    print_bag(bag)
    # Buy a golden apple but not enough money
    print("You want to buy a golden apple.")
    balance, item, amount = purchase_item(balance, "golden_apple", 400)
    bag = put_in_bag(bag, item, amount)
    print_bag(bag)
    print("Thank you for your purchase!")
    print_balance(balance)
    print_bag(bag)

if __name__ == "__main__":
    assert purchase_item(100, "x", 100) == (0, "x", 1)
    assert purchase_item(99, "x", 100) == (99, "x", 0)
    assert purchase_item(100, "x", 20, 2) == (60, "x", 2)
    bag = ["book"]
    assert put_in_bag(bag, "x", 0) == ["book"]
    assert put_in_bag(bag, "x", 2) is bag
    assert bag == ["book", "x", "x"]
    main()

