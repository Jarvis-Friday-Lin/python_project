"""
问题：Implement initialize_game to generate a random secret integer from 1 to 100 and return the initial game state.
翻译：初始化随机秘密数、次数上限和动态范围，返回六项状态列表。

解答上述问题应该掌握的知识：
1、random.randint(a,b)包含a和b两端。
2、状态顺序固定：[秘密数,次数,上限,下界,上界,结束]。
3、False不是字符串'False'；测试固定随机值不应写进解答函数。

答案：返回[random.randint(1,100),0,10,1,100,False]。
来源：2025秋季期中试题，第5题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""
import random

def initialize_game() -> list[int | bool]:
    # randint(a, b) 包含两端：这里可能抽到 1，也可能抽到 100。
    # 六个位置依次保存秘密数、已猜次数、次数上限、下界、上界、是否结束。
    return [random.randint(1, 100), 0, 10, 1, 100, False]


def demo01():
    from unittest.mock import patch
    with patch("random.randint", return_value=64):
        print(initialize_game())


def main():
    print("=== Problem 5(a ===")
    state = initialize_game()
    print(state)
    assert 1 <= state[0] <= 100 and state[1:] == [0,10,1,100,False]


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
