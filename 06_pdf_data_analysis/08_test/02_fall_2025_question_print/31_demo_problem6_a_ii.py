"""
问题（English）：
[3 points] Rotate center 90 degrees clockwise into rot90. You are NOT allowed np.rot90(), loops or comprehensions.

翻译：
将中心3×3顺时针90度旋转，禁止np.rot90与循环/推导式。

解答上述问题应该掌握的知识：
1、[::-1,:]逆转行，.T转置，将原左下移至左上。
2、先转置再逆转行是逆时针。

答案及为什么：
rot90=center[::-1,:].T。
"""
import numpy as np



def main():
    # 还原题目操作；预期错误在此安全捕获。
    img=np.array([[50,60,70,80,90],[55,65,75,85,95],[60,70,80,90,100],[65,75,85,95,105],[70,80,90,100,110]])
    center=img[1:4,1:4]
    rot90=center[::-1,:].T
    print(rot90)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    a = np.array([[1,2,3],[4,5,6]])
    print(a[::-1,:])
    print(a[::-1,:].T)
    print(a.T[::-1,:]) # 对比相反方向

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
