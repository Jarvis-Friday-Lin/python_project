def func(a: int, b: int, c: int, d = 1) -> None:
    print(a)
    print(c)
    pass
def main() -> None:
    func(2, 3, d=1, c=4)

# a = ["Python", "is", "fun!"]
# print(a[3:4:0])
# print(a[3])
# 获取值的时候


a = [1,2,3]
b = a
b[0] = 10
print(a)

c = a.copy()
c[0] = 20
print(c)
print(a)