import numpy as np
import pandas as pd
print("========== Q1(a): short circuit ==========")
def check():
    print("checked")
    return True
if 5 > 0 or check(): print("done")
print("========== Q1(b): shallow copy ==========")
lst = [[1, 2], 3, 4]
copy = lst[:]
copy[0][1] = 99
print(lst)
assert lst == [[1, 99], 3, 4]
print("========== Q1(c): duplicates ==========")
def has_duplicates(data):
    seen = []
    for item in data:
        if item in seen: return True
        seen.append(item)
    return False
print(has_duplicates([1, 2, 2, 3]))
assert has_duplicates([1, 2, 2, 3])
print("========== Q1(d): expected UnboundLocalError ==========")
balance = 100
def withdraw(amount):
    balance = balance - amount
try: withdraw(20)
except UnboundLocalError as error: print(type(error).__name__, str(error))
else: raise AssertionError("Expected UnboundLocalError")
print("========== Q1(e): global ==========")
x = 5
def modify():
    global x
    x = 10
    print(x)
modify()
print(x)
assert x == 10
print("========== Q1(f): mutable element ==========")
my_tuple = (1, 2, [3, 4])
my_tuple[2].append(5)
print(my_tuple)
print("========== Q1(g): recursion ==========")
def count_down(n):
    if n <= 0: return 0
    return n + count_down(n - 2)
print(count_down(7))
assert count_down(7) == 16
print("========== Q1(h): expected ValueError ==========")
try: np.arange(36).reshape(4, -1, -1)
except ValueError as error: print(type(error).__name__, str(error))
else: raise AssertionError("Expected ValueError")
print("========== Q1(i): expected NameError ==========")
class Rect:
    def __init__(*args):
        self.x = float(args[1])
        self.y = float(args[2])
    def area(self): return self.x * self.y
    def area_scaled(self, scale): return self.x * self.y * scale
try:
    r = Rect(5, 10.2)
    print(r.area())
    print(r.area_scaled(2.5))
except NameError as error: print(type(error).__name__, str(error))
else: raise AssertionError("Expected NameError")
print("========== Q1(j): label vs position ==========")
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(s.loc["a":"b"])
print(s.iloc[0:2])
assert s.loc["a":"b"].equals(s.iloc[0:2])
print("========== Answers ==========\nF T T F T F T F T T")
