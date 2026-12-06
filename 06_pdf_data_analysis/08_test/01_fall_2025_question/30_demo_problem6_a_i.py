"""
问题（English）：
[1 point] Use array slicing to extract the center 3x3 region of the given 5x5 img and assign center. No loops or comprehensions.

翻译：
从5×5图像取中心3×3，行列分别1至3。

解答上述问题应该掌握的知识：
1、二维切片array[行,列]；stop不包含末端，1:4产生3项。
2、切片通常是视图。

答案及为什么：
center=img[1:4,1:4]。
"""
import numpy as np



def main():
    # 还原题目操作；预期错误在此安全捕获。
    img=np.array([[50,60,70,80,90],[55,65,75,85,95],[60,70,80,90,100],[65,75,85,95,105],[70,80,90,100,110]])
    center = img[1:4,1:4]
    print(center)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    array = np.arange(20).reshape(4,5)
    print(array[1:3,2:5])
    print(array[1:3,2:5].shape)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
