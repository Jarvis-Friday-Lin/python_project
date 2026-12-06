import numpy as np

def append_to(element, target=[]):
    target.append(element)
    return target

class Q:
    def __init__(self, x=[1]):
        self.val = x
    def func(self):
        self.val.append(1)
    def question(self, num):
        for _ in range(num):
            self.func()
        return sum(self.val)

def main():
    print("=== Q1(a) ===")
    number, string = 10, "10"
    print(number + int(string))
    print(str(number) + string)
    print("=== Q1(b) ===")
    for item in []:
        print(item)
    else:
        print("loop else")
    print("=== Q1(c) ===")
    def f(*args, **kwargs):
        return args, kwargs
    print(f(1, 2, name="Alice"))
    print("=== Q1(d) ===")
    try:
        # compile在解析阶段捕获错例，确保整份演示仍可执行。
        compile("def func(a,b,c): pass\nfunc(a=1, 2, 3)", "original", "exec")
    except SyntaxError as error:
        print(type(error).__name__, error.msg)
    print("=== Q1(e-f) ===")
    print(["Python", "is", "fun!"][:4])
    data = [10, 20]
    def add_item(my_list):
        my_list.append(100)
    add_item(data)
    print(data)
    print("=== Q1(g) ===")
    list1 = append_to(1)
    list2 = append_to(2, [])
    list3 = append_to(3)
    print(list1)
    print("=== Q1(h) ===")
    try:
        print({[1]: "bad"})
    except TypeError as error:
        print(type(error).__name__, error)
    print("=== Q1(i) ===")
    a = np.array([1,2]); b = a; b[0] = 9
    print(a, b is a)
    print("=== Q1(j) ===")
    q = Q
    try:
        print(q.question(5))
    except TypeError as error:
        print(type(error).__name__, error)
    print(Q().question(5))

if __name__ == "__main__":
    main()
