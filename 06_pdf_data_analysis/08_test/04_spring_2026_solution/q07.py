from pathlib import Path
import pandas as pd

def main():
    # 教学文件按要求放在 data/；绝对路径保证从任何工作目录运行均可读到真实CSV。
    path = Path(__file__).resolve().parent / 'data' / 'visits.csv'
    # read_csv(filepath, index_col=0)：把首列 Day 用作行标签。
    visits = pd.read_csv(path, index_col=0)
    # axis=1：按行跨 Website、App 两列相加。
    daily_total = visits.sum(axis=1)
    print('\n'+'='*16+' Q7(a)(b) '+'='*16)
    print(daily_total)
    assert daily_total.tolist() == [200,240,230,270,300]
    assert daily_total.sum() == visits['Website'].sum() + visits['App'].sum()

if __name__ == '__main__':
    main()
