"""
问题（PDF第50页复习题15）：Save a DataFrame to CSV using the ____ method.
翻译：哪个表对象方法保存CSV？

解答上述问题应该掌握的知识：
to_csv(path,index=False)写入文件，不传path返回文本。index=False不写默认行索引；写入会覆盖同名演示输出，不覆盖输入。

答案：to_csv()。
下面main验证原题，demo01用不同输入比较写法；注释不重复抄代码。
"""
from pathlib import Path
import pandas as pd
import numpy as np

pd.set_option("display.unicode.east_asian_width", True)
pd.set_option("display.width", 160)


def main():
    df = pd.DataFrame({'score':[88,95]})
    folder = Path(__file__).resolve().parent/'outputs'
    folder.mkdir(parents=True,exist_ok=True)
    path = folder/'review_scores_saved.csv'
    df.to_csv(path,index=False)
    print("\n===== pd.read_csv(path) =====")
    print(pd.read_csv(path))


def demo01():
    df = pd.DataFrame({'score':[88,95]})
    print("\n===== df.to_csv(index=False) =====")
    print(df.to_csv(index=False))


if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
