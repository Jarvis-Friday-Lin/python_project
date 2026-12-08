"""
问题：Implement get_valid_guess: show attempt/range, reject non-digit and out-of-range input, return a valid integer without incrementing attempts.
翻译：显示当前机会和范围，反复验证输入，不在此处增加次数。

解答上述问题应该掌握的知识：
1、input返回文本；isdigit检查格式，int再转整数。
2、continue重新询问，return退出验证循环。
3、先检查动态上下界，只有合法输入才交给process_guess。
4、isdigit存在Unicode边界，本题按普通十进制输入理解。

答案：abc、4.3、30均不合法（范围51—74时）；64返回，原次数仍为2。
来源：2025秋季期中试题，第5题；完整原题见对应PDF，题目代码见下方main。
答案为自行推导。
"""


# 错误输入不消耗机会，因此在本函数内部反复询问，仅在格式与当前范围都通过后返回，计数交给process_guess。
def get_valid_guess(game_state: list[int | bool]) -> int:
    while True:
        raw = input(f"Attempt {game_state[1] + 1} (Range: {game_state[3]}-{game_state[4]}): ")
        # isdigit() 检查是否全部由数字字符组成；课堂案例中 abc、4.3 都不通过。
        # 不合法就重新输入，尚未进入 process_guess，所以不增加猜测次数。
        # 先排除非数字文本再转int，可避免对abc等普通非法输入转换报错；不通过时重新询问且不计次数。
        if not raw.isdigit():
            print("Invalid input! Please enter a whole number.")
            continue
        # 输入返回字符串，确认格式后转成整数，才能和动态范围作数值比较。
        guess = int(raw)
        # or左侧为真就不再求右侧；判断输出时必须先确认右边函数是否实际被调用。
        if guess < game_state[3] or guess > game_state[4]:
            print(f"Please enter a number between {game_state[3]} and {game_state[4]}.")
            continue
        return guess


def main():
    print("=== Problem 5(b ===")
    from unittest.mock import patch
    state = [64,2,10,51,74,False]
    with patch("builtins.input", side_effect=["abc","4.3","30","64"]):
        print(get_valid_guess(state))
    assert state[1] == 2


if __name__ == "__main__":
    main()
