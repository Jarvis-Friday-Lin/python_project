# 第5题：猜数字游戏

> 本文答案为独立推导，非官方答案。原卷可见手写批注也不代表官方评分意见。

## 完整原题（含原代码与数据）

### 原卷第8页

```text
Problem 5[26 points] Number Guessing Game

Implement a Python number guessing game where the computer generates a random integer
between 1 and 100 (inclusive), and the player has up to 10 attempts to guess it.
The program uses a list to manage the game state with the following structure:
[secret_number,  attempts,  max_attempts,  low_bound,  high_bound,  game_over]
where
      secret_number:  The random integer the player is trying to guess.
      attempts:  How many valid guesses the player has already made.
      max_attempts:  The maximum number of guesses allowed (up to 10).
      low_bound:  The current lowest valid guess; updates to one above any “too low” guess.
      high_bound: The current highest valid guess; updates to one below any “too high” guess.
      game_over:   Whether  the  game  has  ended  (True  if  won  or  attempts  exhausted,  else
     False).

The game intelligently narrows the possible range after each guess.  If a guess number is too
low, the lower bound increases to one above the guess, if too high, the upper bound decreases
to one below the guess number.
Input validation is performed using string methods and conditional checks.  For non-integer
input, display “Invalid input!  Please enter a whole number” and re-prompt without counting
the  attempt.   For  integers  outside  the  current  valid  range  (which  dynamically  updates),
display “Please enter a number between {low             bound} and {high       bound}” and re-prompt.
The attempt counter only increments for valid guesses.  After each valid guess, provide “Too
high!”  or “Too low!”  feedback.  Upon correct guessing, congratulate the player and show the
number of attempts used.  If all 10 attempts are exhausted, reveal the secret number.
The program is written with five functions, three of which have missing implementations as
follows:

importrandom

definitialize_game()->list[int|bool]:
     """
     Returns:
     list[int  |  bool]:  A  list  containing  the  game  state  with  the  following
     elements  in  order:
     secret  number,  current  attempts  count,  maximum  allowed  attempts,
     lower  bound  of  range,  upper  bound  of  range,  and  game  over  status.

     Part  (a):  Set  up  and  return  the  initial  state  for  a  new  game.  The  function
     should  generate  a  random  secret  number  and  initialize  all  game  parameters.
     """
     pass

                                                       8
```

### 原卷第9页

```text
defget_valid_guess(game_state:list[int|bool])->int:
     """
     Parameters:
     game_state:  list  containing  current  game  state

     Returns:
     int:  valid  user  guess  within  current  range

     Part  (b):  Prompt  the  user  for  a  guess  and  validate  the  input.
     Display  the  current  attempt  number  and  valid  range  to  the  user.
     If  the  input  contains  non-digit  characters,  display
     "Invalid  input!  Please  enter  a  whole  number."  and  re-prompt.
     If  the  input  is  an  integer  outside  the  current  valid  range,  display
     an  error  message  "Please  enter  a  number  between  {lower_bound}  and  {higher_bound}."
     and  re-prompt.  Only  return  when  a  valid  integer  within  the  current  range
     is  provided.  The  attempt  counter  should  not  be  incremented  in  this  function.
     """
     pass

defprocess_guess(guess:int,  game_state:list[int|bool])->list[int|bool]:
     """
     Parameters:
     guess:  int  -  the  user's  validated  guess
     game_state:  list  containing  current  game  state

     Returns:
     list[int  |  bool]:  The  updated  game  state,  reflecting  the  incremented  attempt
     counter  and  any  adjustments  based  on  the  user's  guess.

     Part  (c):  Process  the  user's  guess  and  update  the  game  state  accordingly.
     Increment  the  attempt  counter  in  the  game  state.
     If  the  guess  matches  the  secret  number,  display  a  success  message
     "Congratulations!  You  guessed  the  number  {secret  number}  in  {attempt  counter}
     attempts!"  and  mark  the  game  as  over.  If  the  guess  is  too  high  or  too  low,
     provide  appropriate  feedback  "Too  high!"  or  "Too  low!"  to  the  user.
     Update  the  range  bounds  based  on  the  guess  to  narrow  down  the  possibilities.
     Finally,  return  the  updated  game  state.
     """
     pass












                                                      9
```

### 原卷第10页

```text
#  The  following  function  has  been  completed  for  you.
defplay_single_round()->None:
     game_state:list[int|bool]=initialize_game()


     print("Guess  the  number  (1-100)!  You  have  10  attempts.\n")

     whilegame_state[1]<game_state[2]andnotgame_state[5]:
           guess:int=get_valid_guess(game_state)
           game_state=process_guess(guess,  game_state)

     ifnotgame_state[5]:
           print(f"Game  over!  The  secret  number  was{game_state[0]}.")


#  The  following  function  has  been  completed  for  you.
defmain()->None:
     print("===  Number  Guessing  Game  ===\n")

     whileTrue:
           play_single_round()


           play_again:str=input("\nWould  you  like  to  play  again?  (y/n):  ")
           ifplay_againnotin['y','yes']:
                 print("Thanks  for  playing!  Goodbye!")
                 break
           print("\n"+"="*30+"\n")

if__name__=="__main__":
     main()

The  output  of  the  program  after  completing  all  the  functions  should  look  like  this.   The
underlined text shows what the user inputs.

===  Number  Guessing  Game  ===

Guess  the  number  (1-100)!  You  have  10  attempts.

Attempt  1  (Range:  1-100):  abc
Invalid  input!  Please  enter  a  whole  number.
Attempt  1  (Range:  1-100):  4.3
Invalid  input!  Please  enter  a  whole  number.
Attempt  1  (Range:  1-100):  50
Too  low!



                                                      10
```

### 原卷第11页

```text
Attempt  2  (Range:  51-100):  75
Too  high!

Attempt  3  (Range:  51-74):  30
Please  enter  a  number  between  51  and  74.
Attempt  3  (Range:  51-74):  60
Too  low!

Attempt  4  (Range:  61-74):  64
Congratulations!  You  guessed  the  number  64  in  4  attempts!

Would  you  like  to  play  again?  (y/n):  n
Thanks  for  playing!  Goodbye!

(a)[4 points] Implement the function      initialize_game following the instructions given in
     the description.
(b)[11 points] Implement the function      get_valid_guess following the instructions given in
     the description.
(c)[11  points]  Implement  the  function      process_guess  following  the  instructions  given  in
     the description.


































                                                        11
```

## 中文题意（按原页逐项翻译）

### 第8页

第5题，26分，猜数字游戏。

实现Python猜数字游戏：计算机生成1到100（含端点）之间的随机整数，玩家最多猜10次。

用列表管理游戏状态，依次为：秘密数、已猜次数、最大次数、下界、上界、是否结束。

secret_number：玩家要猜的随机整数。

attempts：玩家已经作出的有效猜测次数。

max_attempts：最多允许的猜测次数，上限10次。

low_bound：当前有效猜测的最小值；猜小后改为该次猜测值加1。

high_bound：当前有效猜测的最大值；猜大后改为该次猜测值减1。

game_over：游戏是否结束；猜中或次数耗尽为True，否则False。

每次猜测后缩小范围：猜小则下界提高到猜测数加1，猜大则上界降低到猜测数减1。

通过字符串方法及条件判断验证输入。

非整数输入显示“输入无效！请输入整数”，重新提示且不计次数。

整数超出动态更新的有效范围时，显示“请输入介于{下界}与{上界}之间的数”，重新提示。

仅有效猜测使次数增加；猜错反馈“太大！”或“太小！”，猜中则祝贺并显示次数；10次用尽应公布秘密数。

程序由五个函数组成，其中三个函数缺失实现，如原代码所示。

返回整数或布尔值列表：秘密数、当前次数、最大次数、范围下界、范围上界、结束状态，顺序不可改变。

(a) 建立并返回新游戏初始状态，随机产生秘密数并初始化所有游戏参数。

### 第9页

参数game_state：含当前游戏状态的列表。

返回整数：当前范围内用户的有效猜测。

(b) 提示玩家猜数并验证输入；显示当前尝试序号及有效范围。

若输入包含非数字字符，显示“输入无效！请输入整数。”并重新提示。

输入为整数但超出范围时，显示“请输入介于{下界}与{上界}之间的数。”并重新提示。

只有提供范围内有效整数才返回；本函数不得增加尝试次数。

参数guess：已验证的整数猜测；game_state：当前游戏状态列表。

返回更新后的游戏状态列表，包含递增后的次数及基于本次猜测作出的其他更新。

(c) 处理猜测并更新状态；增加状态中的尝试次数。

猜中时显示“恭喜！你用了{次数}次猜中数字{秘密数}！”并标记游戏结束。

若猜大或猜小，分别反馈“太大！”或“太小！”。

根据猜测更新上下界以缩小可能范围；最后返回新游戏状态。

### 第10页

下面的函数已完成（play_single_round与main均已给定）。

完成全部函数后的程序输出如下；原卷下划线表示用户输入。

数字猜测游戏／猜1到100之间的数！你有10次机会。

第1次（范围1—100），输入abc；提示输入无效，请输入整数。

仍是第1次，输入4.3；仍无效且不计次数。

第1次有效猜测50；太小。

### 第11页

第2次，范围51—100，猜75；太大。

第3次，范围51—74，输入30；要求输入51至74之间的数，不计次数。

仍是第3次，猜60；太小。

第4次，范围61—74，猜64；恭喜，4次猜中64。

是否再玩一次（y/n）？输入n；感谢游玩，再见！

(a) 4分，按描述实现initialize_game。

(b) 11分，按描述实现get_valid_guess。

(c) 11分，按描述实现process_guess。

## 自推答案与逐步解析

(a) 初始状态必须是[random.randint(1,100),0,10,1,100,False]。randint的两个端点均包含；不能写randint(0,100)或把秘密数永久固定为64。64仅用于自动测试模拟随机结果。

(b) 在while True中读取字符串。显示序号为attempts+1，不能在这里递增次数。先用isdigit拒绝abc、4.3、负号等含非数字字符的输入；再转int，判断low_bound <= guess <= high_bound。无效时打印错误并continue；有效时return。空字符串的isdigit也为False。课堂题按普通十进制输入理解；Unicode上标²会isdigit为True但int失败，是原题验证方案本身的边界，不冒称能处理所有Unicode数字。

(c) 每个有效guess先令attempts+=1。猜中则打印祝贺并把game_over=True。猜小则打印Too low!且low_bound=guess+1；猜大则打印Too high!且high_bound=guess−1。不能只把边界改成guess，否则下一次还能重复已排除数字。

样例完整状态轨迹（秘密数64）：
- abc、4.3都不是有效整数，次数仍0、范围1—100。
- 猜50：次数1，范围51—100。
- 猜75：次数2，范围51—74。
- 输入30：越界，不计次数；仍次数2、范围51—74，提示仍是Attempt 3。
- 猜60：次数3，范围61—74。
- 猜64：次数4，game_over=True，祝贺使用4次。
- 输入n后不属于['y','yes']，main打印结束语并break。原main区分大小写，不自动接受Y或YES。

**原题内部冲突与本解兼容方式：** 第8页定义“猜中或耗尽”均令game_over=True，但第10页给定play_single_round仅在not game_over时打印失败。若process_guess在耗尽时仅置True，失败秘密数就永不显示；若为迎合round而留False，又违反状态定义。本解保留给定round/main的函数体，在process_guess第10次猜错时同时置True并打印一次Game over!及秘密数；round看到True不会重复打印。第10次猜中走胜利分支，不能再打印失败。

考场答案仅三个缺失函数。demo中的automated_demo、mock输入和输出捕获属于课外验证，不受考场禁止额外辅助函数的限制，也不应抄进考场答案。默认自动运行固定随机64，输入序列abc,4.3,50,75,30,60,64,n，与原卷逐行对应。--play才调用原main使用真实random.randint随机游戏。

另测秘密数100、连续有效猜1至10：第10次时状态[100,10,10,11,100,True]，打印失败恰好一次并揭示100。独立验证无效输入不改变attempts，get_valid_guess只返回有效数，initialize_game确实调用randint(1,100)。

## 可运行代码

下面完整文件含考场函数和独立演示／测试区。自动测试工具不是额外考场答案。

```python
"""Q5：默认自动复现；python 05_number_guessing_demo.py --play 开启真正随机交互。
考场实现：initialize_game、get_valid_guess、process_guess。
给定play_single_round/main保持原逻辑；自动演示工具仅用于本地测试。
"""
import random

def initialize_game() -> list[int | bool]:
    return [random.randint(1, 100), 0, 10, 1, 100, False]

def get_valid_guess(game_state: list[int | bool]) -> int:
    while True:
        raw = input(f"Attempt {game_state[1] + 1} (Range: {game_state[3]}-{game_state[4]}): ")
        if not raw.isdigit():
            print("Invalid input! Please enter a whole number.")
            continue
        guess = int(raw)
        if guess < game_state[3] or guess > game_state[4]:
            print(f"Please enter a number between {game_state[3]} and {game_state[4]}.")
            continue
        return guess

def process_guess(guess: int, game_state: list[int | bool]) -> list[int | bool]:
    game_state[1] += 1
    if guess == game_state[0]:
        print(f"Congratulations! You guessed the number {game_state[0]} in {game_state[1]} attempts!")
        game_state[5] = True
    else:
        if guess < game_state[0]:
            print("Too low!")
            game_state[3] = guess + 1
        else:
            print("Too high!")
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

```

运行：`python3 05_number_guessing_demo.py`。

