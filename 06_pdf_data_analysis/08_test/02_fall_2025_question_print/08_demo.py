import numpy as np

def attendance(scores):
    # where先把请假变为0；isnan只标记请假，缺勤0仍计入次数。
    return np.sum(np.where(np.isnan(scores),0,scores),axis=1),np.count_nonzero(~np.isnan(scores),axis=1)

def exercise(scores):
    # 每行升序排序，取最大四项后按行求和。
    return np.sum(np.sort(scores,axis=1)[:,-4:],axis=1)

def total(att,count,exe):
    return (att+exe)/(count+40)*10

def to_num(c):
    # 题面假定已实现；这里用ord模拟给定示例的字符转换。
    return ord(c)

def pa_sum(submission):
    return sum(map(to_num,submission))

def pairwise(differences):
    # 新增行列轴后广播成n×n差值矩阵。
    return np.abs(differences[:,np.newaxis]-differences[np.newaxis,:])

def get_students(ids,pairs):
    work = np.abs(pairs)
    # 排除自身配对；复制后填对角线，保留调用方矩阵。
    np.fill_diagonal(work,np.max(work)+1)
    # where返回行索引与列索引组成的元组。
    rows,cols = np.where(work==np.min(work))
    ordered = np.sort(ids[np.array([rows[0],cols[0]])])
    return ordered[0],ordered[1]

def main():
    print("=== Q8(a) ===")
    att_scores = np.array([[1,1,1,1,1,1,1,1,1,1],[0,1,0,1,0,1,0,1,0,1],[1,np.nan,1,1,1,1,1,1,1,1]])
    att,count = attendance(att_scores)
    print(att,count)
    exercise_scores = np.array([[10,10,9.5,9.5,10],[9,9,9,9,10],[10,10,10,10,10]])
    exe = exercise(exercise_scores)
    print(exe)
    print(total(att,count,exe))
    print("=== Q8(b) ===")
    ids = [21000000,21000001,21000002]
    submissions = ["ABC","AB","ZZZ"]
    nums = []
    for s in submissions:
        nums.append(pa_sum(s))
    print(nums)
    p = pairwise(np.array(nums))
    print(p)
    print(get_students(np.array(ids),p))

if __name__ == "__main__":
    main()
