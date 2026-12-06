"""Q5：默认自动复现；python 05_number_guessing_demo.py --play 开启真正随机交互。
考场实现：initialize_game、get_valid_guess、process_guess。
给定play_single_round/main保持原逻辑；自动演示工具仅用于本地测试。
"""
import random

def initialize_game() -> list[int | bool]:
    # randint(a, b) 包含两端：这里可能抽到 1，也可能抽到 100。
    # 六个位置依次保存秘密数、已猜次数、次数上限、下界、上界、是否结束。
    return [random.randint(1, 100), 0, 10, 1, 100, False]

def get_valid_guess(game_state: list[int | bool]) -> int:
    while True:
        raw = input(f"Attempt {game_state[1] + 1} (Range: {game_state[3]}-{game_state[4]}): ")
        # isdigit() 检查是否全部由数字字符组成；课堂案例中 abc、4.3 都不通过。
        # 不合法就重新输入，尚未进入 process_guess，所以不增加猜测次数。
        if not raw.isdigit():
            print("Invalid input! Please enter a whole number.")
            continue
        # 输入返回字符串，确认格式后转成整数，才能和动态范围作数值比较。
        guess = int(raw)
        if guess < game_state[3] or guess > game_state[4]:
            print(f"Please enter a number between {game_state[3]} and {game_state[4]}.")
            continue
        return guess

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

# The following function has been completed for you.
def play_single_round() -> None:
    game_state: list[int | bool] = initialize_game()
    print("Guess the number (1-100)! You have 10 attempts.\n")
    while game_state[1] < game_state[2] and not game_state[5]:
        guess: int = get_valid_guess(game_state)
        game_state = process_guess(guess, game_state)
    if not game_state[5]:
        print(f"Game over! The secret number was {game_state[0]}.")

# The following function has been completed for you.
def main() -> None:
    print("=== Number Guessing Game ===\n")
    while True:
        play_single_round()
        play_again: str = input("\nWould you like to play again? (y/n): ")
        if play_again not in ['y', 'yes']:
            print("Thanks for playing! Goodbye!")
            break
        print("\n" + "="*30 + "\n")

def automated_demo():
    import io
    from contextlib import redirect_stdout
    from unittest.mock import patch
    answers = iter(["abc", "4.3", "50", "75", "30", "60", "64", "n"])
    def mock_input(prompt):
        answer = next(answers)
        print(prompt + answer)
        return answer
    with patch("random.randint", return_value=64), patch("builtins.input", side_effect=mock_input):
        main()
    with patch("random.randint", return_value=100), patch("builtins.input", side_effect=[str(i) for i in range(1, 11)]):
        output = io.StringIO()
        with redirect_stdout(output):
            play_single_round()
        assert output.getvalue().count("Game over! The secret number was 100.") == 1
    state = [100, 0, 10, 1, 100, False]
    with redirect_stdout(io.StringIO()):
        for guess in range(1, 11):
            process_guess(guess, state)
    assert state == [100, 10, 10, 11, 100, True]
    state = [64, 0, 10, 51, 74, False]
    with patch("builtins.input", side_effect=["abc", "4.3", "30", "64"]), redirect_stdout(io.StringIO()):
        assert get_valid_guess(state) == 64
    assert state[1] == 0
    with redirect_stdout(io.StringIO()):
        assert process_guess(64, state)[5] is True
    assert state[1] == 1
    with patch("random.randint", return_value=1) as randint:
        assert initialize_game() == [1, 0, 10, 1, 100, False]
        randint.assert_called_once_with(1, 100)
    # isdigit对某些Unicode数字为True但int不能解析，如²；题目按课堂普通输入处理。
    print("自动测试通过（含10次耗尽与无效输入不计次数）。")

if __name__ == "__main__":
    import sys
    if "--play" in sys.argv:
        main()
    else:
        automated_demo()

