from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def process(img):
    center = img[1:4,1:4]
    # 行倒序后转置，等价于顺时针90度旋转。
    rot90 = center[::-1,:].T
    # hstack按列拼接两个行数相同的块。
    combined = np.hstack((rot90[:2,:2],rot90[-2:,-2:]))
    return center,rot90,combined

def main():
    print("=== Q6(a) ===")
    img = np.array([[50,60,70,80,90],[55,65,75,85,95],[60,70,80,90,100],[65,75,85,95,105],[70,80,90,100,110]])
    center,rot90,combined = process(img)
    print(center)
    print(rot90)
    print(combined)
    print("=== Q6(b) ===")
    base = Path(__file__).resolve().parent
    # index_col=0把星期列作为行索引；axis=1横跨时间列。
    temperature = pd.read_csv(base/"temperature.csv",index_col=0)
    daily_min_max = (temperature.min(axis=1),temperature.max(axis=1))
    print(daily_min_max[0])
    print(daily_min_max[1])
    fig,ax = plt.subplots(figsize=(10,7))
    ax.plot(daily_min_max[1],label="Daily Max")
    ax.plot(daily_min_max[0],label="Daily Min")
    ax.legend()
    plt.xticks(rotation=45)
    fig.savefig(base/"temperature.png")
    plt.close(fig)

if __name__ == "__main__":
    main()
