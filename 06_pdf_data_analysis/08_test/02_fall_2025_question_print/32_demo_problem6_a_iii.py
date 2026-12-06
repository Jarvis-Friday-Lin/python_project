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
    # 还原题目操作；预期错误在此安全捕获。
    img=np.array([[50,60,70,80,90],[55,65,75,85,95],[60,70,80,90,100],[65,75,85,95,105],[70,80,90,100,110]])
    center=img[1:4,1:4]
    rot90=center[::-1,:].T
    combined=np.hstack((rot90[:2,:2],rot90[-2:,-2:]))
    print(combined)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    left=np.array([[1],[2]])
    right=np.array([[3,4],[5,6]])
    joined=np.hstack((left,right))
    print(joined,joined.shape)

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
