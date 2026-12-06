"""
问题（English）：
[3 points] Implement total(att,count,exe) returning lab totals out of 10. Excused labs are excluded, so attainable points need not be 50. Inputs have matching lengths and students. No loops, comprehensions or non-NumPy functions.

翻译：
由考勤分、应到次数、最佳四练习总分计算十分制总分；请假降低满分，三数组同长度。

解答上述问题应该掌握的知识：
1、NumPy逐元素运算；分子att+exe，分母count+40，乘10折算。
2、不可统一除50。

答案及为什么：
(att+exe)/(count+40)*10，结果[9.9,8.4,10]。
"""
import numpy as np

def total(att,count,exe):
    return (att+exe)/(count+40)*10

def main():
    # 还原题目操作；预期错误在此安全捕获。
    print(total(np.array([10.,5.,9.]),np.array([10,10,9]),np.array([39.5,37.,40.])))

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    att=np.array([8.,8.])
    count=np.array([10,8])
    exe=np.array([40.,40.])
    print("相同得分不同满分",total(att,count,exe))

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
