"""
问题（PDF第28页复习题12）：
You can save a figure to a file using the fig.savefig() method, which allows saving in various _____.

翻译：fig.savefig()允许把图保存为不同的什么？
解答上述问题应该掌握的知识：PNG是位图，PDF通常可保留线条和文字的矢量表示；后缀通常用于推断保存格式。
答案：formats（文件格式）。
"""

import matplotlib.pyplot as plt


def main():
    from pathlib import Path
    # 补充演示数据；所有输出放在脚本旁的outputs中，避免依赖当前工作目录。
    fig, ax = plt.subplots()
    ax.plot([0, 1, 2], [2, 4, 6])
    output_dir = Path(__file__).resolve().parent / "outputs"
    output_dir.mkdir(parents=True, exist_ok=True)
    png_path = output_dir / "review_formats.png"
    pdf_path = output_dir / "review_formats.pdf"
    fig.savefig(png_path, dpi=150)  # dpi控制PNG像素密度，不改变figsize英寸尺寸。
    fig.savefig(pdf_path)  # 换后缀，保存相同Figure的PDF版本。
    print("\n===== png_path =====")
    print(png_path)  # PNG输出位置；重复运行覆盖同名演示输出。
    print("\n===== pdf_path =====")
    print(pdf_path)  # PDF输出位置。
    plt.close(fig)


if __name__ == "__main__":
    main()

