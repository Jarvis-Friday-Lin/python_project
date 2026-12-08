# 本题每行是一名学生或一种商品，需要合并同一行的各列，因此压缩列这一轴，而保留行的身份。
"""
问题（English）：
[4 points] Implement attendance(scores), returning a tuple of attendance scores and counted lab numbers as 1D arrays. Excused scores are np.nan; input has 10 columns. No loops, comprehensions or non-NumPy functions.

翻译：
考勤十列，nan请假不计入应到次数，返回考勤总分、应计次数两个一维数组。

解答上述问题应该掌握的知识：
1、isnan标记请假，~逻辑取反；where(condition,0,scores)把请假替换为0，sum(axis=1)按学生求和；count_nonzero数非nan。

答案及为什么：
return np.sum(np.where(np.isnan(scores),0,scores),axis=1),np.count_nonzero(~np.isnan(scores),axis=1)。
"""
import numpy as np

# 0是缺席、NaN是获准请假；请假既不加分也不计入分母，而缺席仍计入，因此得分与应计次数必须分别计算。
def attendance(scores):
    # where先把请假变为0；isnan只标记请假，缺勤0仍计入次数。
    # 本题每行是一名学生或一种商品，需要合并同一行的各列，因此压缩列这一轴，而保留行的身份。
    return np.sum(np.where(np.isnan(scores),0,scores),axis=1),np.count_nonzero(~np.isnan(scores),axis=1)

def main():
    scores=np.array([[1,1,1,1,1,1,1,1,1,1],[0,1,0,1,0,1,0,1,0,1],[1,np.nan,1,1,1,1,1,1,1,1]])
    print(attendance(scores))


if __name__ == "__main__":
    main()
