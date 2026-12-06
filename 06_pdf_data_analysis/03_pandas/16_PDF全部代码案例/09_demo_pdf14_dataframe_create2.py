"""
问题（PDF第14页，案例目标）：
Creating a DataFrame from Unequal Series: inspect alignment, missing entries and dtypes.

翻译：
将长度不同的Series对齐成表，检查缺失和类型并转换可空整数。

解答上述问题应该掌握的知识：
1、Series组成表按标签并集对齐，不是只取最短长度。
2、缺失用NaN表示，普通int列可能升为float。
3、astype("Int64")可保留整数与<NA>；Int64大小写敏感。
4、isna检查缺失，不能把缺失直接解释为0。

答案：
表为4行3列；C的Units Sold缺失，D的Cost与Units Sold缺失。Sales整列保持整数；Cost与Units Sold为float；Cost转Int64后D为<NA>。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    sales = pd.Series([100, 150, 200, 250],
    index=['Product A', 'Product B', 'Product C', 'Product D'])
    cost = pd.Series([80, 90, 120], index=['Product A', 'Product B', 'Product C'])
    units_sold = pd.Series([20, 30], index=['Product A', 'Product B'])
    df = pd.DataFrame({'Sales': sales, 'Cost': cost, 'Units Sold': units_sold})
    print("\n===== df =====")
    print(df)


def demo01():
    sales = pd.Series([100, 150, 200, 250],
    index=['Product A', 'Product B', 'Product C', 'Product D'])
    cost = pd.Series([80, 90, 120], index=['Product A', 'Product B', 'Product C'])
    units_sold = pd.Series([20, 30], index=['Product A', 'Product B'])
    df = pd.DataFrame({'Sales': sales, 'Cost': cost, 'Units Sold': units_sold})

    # 批注补充：缺失使普通整数列提升为浮点数；缺失并不等于成本为 0。
    print("\n===== df.dtypes =====")
    print(df.dtypes)
    print("\n===== df.shape =====")
    print(df.shape)
    # PDF 扩展：Int64（大写 I）可同时保存整数和缺失。
    print("\n===== df[\"Cost\"].astype(\"Int64\") =====")
    print(df["Cost"].astype("Int64"))
    assert df.shape == (4, 3) and pd.isna(df.loc["Product D", "Cost"])

    a = pd.Series([1], index=["left"])
    b = pd.Series([2], index=["right"])
    # 完全不同标签仍保留两行；观察每列各有一个缺失。
    aligned = pd.DataFrame({"A": a, "B": b})
    print("\n===== aligned =====")
    print(aligned)
    print("\n===== aligned.isna().sum() =====")
    print(aligned.isna().sum())


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
