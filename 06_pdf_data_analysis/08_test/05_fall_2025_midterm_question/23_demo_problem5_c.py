"""
问题：Implement process_guess to increment valid attempts, provide feedback, narrow bounds, mark success and return updated state.
翻译：处理有效猜测，修改次数、范围与结束标记；耗尽次数时揭示秘密数。

解答上述问题应该掌握的知识：
1、列表原地更新会由调用方看到；返回的仍可为同一列表。
2、猜小用guess+1、猜大用guess-1排除已知错误值。
3、第10次猜中仍是成功，不能误报失败。
4、题干耗尽也True与给定round失败判断不一致，本解在耗尽分支打印失败一次并置True。

答案：秘密64，依次50、75、60、64，范围1—100→51—100→51—74→61—74，4次猜中。
来源：2025秋季期中试题，第5题；完整原题见对应PDF，题目代码见下方main。
说明：答案为自行推导；main是题目解答，demo01是辅助理解，不属于考场提交内容。
"""


def process_guess(guess: int, game_state: list[int | bool]) -> list[int | bool]:
    # 调用前已确认本次猜测有效，只有这里才计入一次。
    game_state[1] += 1
    if guess == game_state[0]:
        print(f"Congratulations! You guessed the number {game_state[0]} in {game_state[1]} attempts!")
        game_state[5] = True
    else:
        if guess < game_state[0]:
            print("Too low!")
            # 猜小的值已经排除，因此下一次允许的最小值是 guess+1。
            game_state[3] = guess + 1
        else:
            print("Too high!")
            # 同理，猜大的值也排除在下一次范围之外。
            game_state[4] = guess - 1
        if game_state[1] >= game_state[2]:
            game_state[5] = True
            # 原round的if not game_over无法处理“耗尽也True”；
            # 在此处输出一次失败，保留给定调用方。
            print(f"Game over! The secret number was {game_state[0]}.")
    return game_state


def demo01():
    state = [100,9,10,10,100,False]
    process_guess(10, state)
    print(state)
    assert state[1] == 10 and state[5] is True


def main():
    print("=== Problem 5(c ===")
    state = [64,0,10,1,100,False]
    for guess in [50,75,60,64]:
        process_guess(guess, state)
        print(state)
    assert state[1] == 4 and state[5] is True


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
