"""Q1：自推判断与输出验证。"""
import copy
import io
from contextlib import redirect_stdout

def main():
    # 数值不可变；赋值改绑定，不是改整数对象。
    a, b = 10, 23
    a, b = b, a
    assert f"{a}{b}" == "2310"
    x = 0
    assert not (x and 10 / x > 1)  # and 短路，不执行除零。
    stream = io.StringIO()
    with redirect_stdout(stream):
        my_var = None
        if my_var == None:
            print("h", sep="a", end="a")  # sep只分隔多个参数；end替换默认换行。
        if my_var is None:
            print("h", sep="a", end="a")
        print()
    assert stream.getvalue() == "haha\n"
    stream = io.StringIO()
    with redirect_stdout(stream):
        counter = 0
        while counter < 3:
            counter += 1
            if counter == 3:
                break
        else:
            print("Success")  # break使循环else不执行。
    assert stream.getvalue() == ""
    assert "".join(x for x in "COMP1023" if x.isdigit() and int(x) % 2) == "13"
    assert type(range(5)[0:2]) is range
    assert [1, 2, 3, 4, 5][10:] == []
    def no_return():
        pass
    assert no_return() is None
    original = [[1, 2, 3], [4, 5, 6]]
    shallow = copy.copy(original)
    shallow[0][0] = 99
    assert original == [[99, 2, 3], [4, 5, 6]]
    answers = [False, False, False, True, False, True, True, False, True, True]
    print("题号", "判断", sep=" | ")
    for label, result in zip("abcdefghij", answers):
        print(label, "T" if result else "F", sep=" | ")
    print("全部10项验证通过。")

if __name__ == "__main__":
    main()

