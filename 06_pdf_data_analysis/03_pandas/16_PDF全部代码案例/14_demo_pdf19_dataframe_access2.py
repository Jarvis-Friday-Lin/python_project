"""
问题（PDF第19页，案例目标）：
Accessing DataFrame Values: convert mixed-type and numeric columns to NumPy arrays.

翻译：
把混合类型表格转为数组，观察dtype，并单独提取数值列作计算。

解答上述问题应该掌握的知识：
1、df.values与to_numpy()都移除行列标签，混合字符串与数字通常产生object数组。
2、df[[列1,列2]]保留二维表且按指定列序返回；Series.mean()求平均值。
3、不要依赖返回数组修改原表，需独立数据时to_numpy(copy=True)。

答案：
arr三行分别Alice30/70000、Bob25/80000、Charlie35/120000，dtype=object；仅Age/Salary得到整数二维数组；Salary平均90000。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [30, 25, 35],
    'Salary': [70000, 80000, 120000]
    }
    df = pd.DataFrame(data)
    arr = df.values# Convert DataFrame to NumPy array
    print("\n===== arr =====")
    print(arr)


def demo01():
    data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [30, 25, 35],
    'Salary': [70000, 80000, 120000]
    }
    df = pd.DataFrame(data)
    arr = df.values

    # 批注补充：数组不保留行列标签；混合文本和数字通常得到 object 类型。
    print("\n===== arr.dtype =====")
    print(arr.dtype)
    print("\n===== df.to_numpy() =====")
    print(df.to_numpy())
    # 数值算法只取数值列；两列按所给的顺序返回。
    print("\n===== df[[\"Age\", \"Salary\"]].to_numpy() =====")
    print(df[["Age", "Salary"]].to_numpy())
    print("\n===== df[\"Salary\"].mean() =====")
    print(df["Salary"].mean())

    numeric = pd.DataFrame({"x": [1, 2], "y": [3, 4]})
    # copy=True取得可独立修改的数组；不会把999写回原表。
    independent = numeric.to_numpy(copy=True)
    independent[0, 0] = 999
    print("\n===== independent =====")
    print(independent)
    print("\n===== numeric =====")
    print(numeric)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
