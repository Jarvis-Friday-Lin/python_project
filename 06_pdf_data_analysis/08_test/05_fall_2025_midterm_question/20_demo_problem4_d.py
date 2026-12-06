"""
问题：Implement purchase_item: deduct price*amount if affordable; otherwise keep balance and return quantity 0.
翻译：余额足够则扣总价，余额不足则不扣钱、购买数量返回0；默认购买1件。

解答上述问题应该掌握的知识：
1、amount=1是默认参数，可用关键字amount=2覆盖。
2、>=包含刚好买得起的边界。
3、返回余额、物品、数量三个值，由调用方拆包再放入背包。

答案：500买100的剑后400；再买两瓶20的药后360；400的苹果买不起，仍360、数量0。
来源：2025秋季期中试题，第4题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


def purchase_item(balance, item, price, amount=1):
    cost = price * amount
    if balance >= cost:
        return balance - cost, item, amount
    return balance, item, 0


def demo01():
    print(purchase_item(100, "x", 100))
    print(purchase_item(balance=100, item="x", price=20, amount=2))


def main():
    print("=== Problem 4(d ===")
    balance, item, amount = purchase_item(360, "golden_apple", 400)
    print(balance, item, amount)
    assert amount == 0 and balance == 360


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
