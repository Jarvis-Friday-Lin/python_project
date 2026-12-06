"""
问题：
(a)The following program will print bothcheckedanddone.

翻译：
程序是否同时打印checked和done？

解答上述问题应该掌握的知识：
or从左到右短路求值：左真时不执行右操作数；and左假时不执行右操作数。函数调用可能产生打印副作用，只有执行了函数体才会打印。

答案：
F；x>0为真，不调用check，仅打印done。

原题来源：2026春季题卷第3–5页；官方细则见对应解析PDF。
"""
import numpy as np
import pandas as pd

def main():
    namespace={"np":np,"pd":pd}
    exec('def check():\n print("checked")\n return True\nx=5\nif x>0 or check(): print("done")',namespace)

def demo01():
    calls=[]
    result = True or calls.append("called")
    print(result, calls)
    result = False or 7
    print(result)  # or返回被选中的操作数，未必是bool。

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
