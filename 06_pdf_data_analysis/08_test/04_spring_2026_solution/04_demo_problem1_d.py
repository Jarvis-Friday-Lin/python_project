"""
问题：
(d)The following program prints80.

     balance:int=100

翻译：
所示withdraw程序是否打印80？

解答上述问题应该掌握的知识：
函数体对名字赋值使它默认成为局部名字；balance=balance-amount先读右边，因此局部balance尚未赋值。global声明才可重绑定模块变量。UnboundLocalError是NameError的子类。try/except可以展示错误而不中断其他示例。

答案：
F；抛UnboundLocalError，不会打印80。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    try:
        exec('balance=100\ndef withdraw(amount):\n balance=balance-amount\nwithdraw(20)\nprint(balance)',namespace)
    except UnboundLocalError as exc:
        print("预期异常：",type(exc).__name__,exc)
    else:
        raise AssertionError("原题应出现UnboundLocalError")

def demo01():
    code="balance=100\ndef withdraw(amount):\n global balance\n balance-=amount\nwithdraw(20)\nprint(balance)"
    exec(code)  # 修正示例：global允许修改模块级balance。

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
