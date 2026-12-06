"""
问题：Example: import numpy as np; grid=np.indices((2,3)); print(grid.shape); print(grid[0]); print(grid[1]).
翻译：附录示例：建立2行3列的索引网格，输出其形状、行坐标和列坐标。
原试卷页码：16。

解答上述问题应该掌握的知识：
1、np.indices(dimensions)为每个轴建立坐标网格，形状为(len(dimensions),*dimensions)。
2、grid[0]是行坐标，grid[1]是列坐标；这段附录代码可产生三维，不受仅限pair_dist的禁令。

答案：grid.shape=(2,2,3)；grid[0]=[[0,0,0],[1,1,1]]；grid[1]=[[0,1,2],[0,1,2]]。
"""
import numpy as np


def main():
    grid=np.indices((2,3))
    print(grid.shape)
    print(grid[0])
    print(grid[1])
    assert grid.shape==(2,2,3)


def demo01():
    # 一维与二维网格对比，理解新增的第0轴。
    one=np.indices((4,))
    two=np.indices((1,4))
    print(one,one.shape)
    print(two,two.shape)
    assert one.shape==(1,4) and two.shape==(2,1,4)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
