"""
问题（PDF第13页，案例目标）：
Creating a DataFrame from Series: combine sales, cost and units using product labels.

翻译：
把销售额、成本、销量三列Series按产品标签合成表，并计算销售额减成本。

解答上述问题应该掌握的知识：
1、DataFrame({列名:Series})建立二维表，每个Series按行标签对齐。
2、df[列名]返回Series；同标签两列相减按标签配对。
3、计算应遵循单位，金额减金额有意义。

答案：
Product A行100/80/20，B行150/90/30，C行200/120/15；Sales-Cost分别20、60、80，shape为(3,3)。
"""

import pandas as pd

# 直接使用Pandas表格输出，并保留中文宽度设置。
pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.unicode.ambiguous_as_wide", True)
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)

def main():
    sales = pd.Series([100, 150, 200], index=['Product A', 'Product B', 'Product C'])
    cost = pd.Series([80, 90, 120], index=['Product A', 'Product B', 'Product C'])
    units_sold = pd.Series([20, 30, 15], index=['Product A', 'Product B', 'Product C'])
    df = pd.DataFrame({'Sales': sales, 'Cost': cost, 'Units Sold': units_sold})
    print("\n===== df =====")
    print(df)


def demo01():
    sales = pd.Series([100, 150, 200], index=['Product A', 'Product B', 'Product C'])
    cost = pd.Series([80, 90, 120], index=['Product A', 'Product B', 'Product C'])
    units_sold = pd.Series([20, 30, 15], index=['Product A', 'Product B', 'Product C'])
    df = pd.DataFrame({'Sales': sales, 'Cost': cost, 'Units Sold': units_sold})

    # PDF 标记的扩展：两列按同一产品标签逐项相减，销售额不能和件数相减。
    print("\n===== df[\"Sales\"] - df[\"Cost\"] =====")
    print(df["Sales"] - df["Cost"])
    assert df.shape == (3, 3)

    revenue = pd.Series([100, 200], index=["A", "B"])
    expense = pd.Series([120, 70], index=["B", "A"])
    # 顺序不同仍按标签匹配，避免把A销售额错减B成本。
    print("\n===== revenue - expense =====")
    print(revenue - expense)


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
