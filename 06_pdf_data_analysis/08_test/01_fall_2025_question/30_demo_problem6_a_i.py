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
    # 5×5表的中心三行三列是位置1、2、3，所以切片终点写4，不能把右端也当作包含。
    img=np.array([[50,60,70,80,90],[55,65,75,85,95],[60,70,80,90,100],[65,75,85,95,105],[70,80,90,100,110]])
    center = img[1:4,1:4]
    print(center)


if __name__ == "__main__":
    main()
