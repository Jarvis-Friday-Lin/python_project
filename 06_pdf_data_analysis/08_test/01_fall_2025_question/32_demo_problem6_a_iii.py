"""
问题（English）：
[3 points] Extract top-left and bottom-right 2x2 blocks from rot90 and concatenate horizontally into combined, a 2x4 array. No loops or comprehensions.

翻译：
取旋转后左上和右下2×2，水平拼为2×4。

解答上述问题应该掌握的知识：
1、[:2,:2]取左上；[-2:,-2:]取右下；np.hstack((a,b))按列拼接，两个块行数须相同。

答案及为什么：
[[75,70,80,75],[85,80,90,85]]。
"""
import numpy as np



def main():
    img=np.array([[50,60,70,80,90],[55,65,75,85,95],[60,70,80,90,100],[65,75,85,95,105],[70,80,90,100,110]])
    center=img[1:4,1:4]
    rot90=center[::-1,:].T
    # combined=np.hstack((rot90[:2,:2],rot90[-2:,-2:]))
    # hstack
    # 是水平拼接，对二维数组就是沿列方向axis = 1
    # 拼接，等价于：np.concatenate((A, B), axis=1)
    combined=np.hstack((rot90[:2,:2],rot90[1:3,1:3]))

    # vstack
    # 是垂直拼接，对二维数组就是沿行方向axis = 0
    # 拼接，等价于：
    # np.concatenate((A, B), axis=0)
    combined=np.vstack((rot90[:2,:2],rot90[1:3,1:3]))

    # stack而是新增一个维度再堆叠。axis = 0
    # 表示新增的第0维，把A、B当成两层。
    combined=np.stack((rot90[:2,:2],rot90[1:3,1:3]), axis=0)

    # 新增第1维堆叠(2, 2, 2)，
    # combined[:, 0, :] = A, combined[:, 1, :] = B
    combined=np.stack((rot90[:2,:2],rot90[1:3,1:3]), axis=1)
    print(combined)

def demo01():
    left=np.array([[1],[2]])
    right=np.array([[3,4],[5,6]])
    joined=np.hstack((left,right))
    print(joined,joined.shape)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
