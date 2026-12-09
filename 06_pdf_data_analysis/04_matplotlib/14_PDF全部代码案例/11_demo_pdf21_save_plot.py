"""
问题（PDF第21页案例）：Save a Plot to File
翻译：画两条线，并把整张图保存为图片文件。

解答上述问题应该掌握的知识：
1、fig.savefig(path)保存该Figure；文件扩展名通常决定PNG/JPG/PDF等输出格式。
2、savefig保存文件，不负责弹出图窗；无需show也可以保存，通常应在show之前保存。
3、运行适配：原页保存test.png到工作目录，这里改为当前脚本旁的outputs/test.png，便于在PyCharm定位。

答案：生成outputs/test.png，包含y=[2,4,6]与y=[3,6,9]两条折线；重复运行覆盖该演示图片。
"""

from pathlib import Path
import matplotlib.pyplot as plt


def main():
    fig, ax = plt.subplots(figsize=(3, 2))
    ax.plot([0, 1, 2], [2, 4, 6])
    ax.plot([0, 1, 2], [3, 6, 9])
    # __file__是当前脚本路径，resolve().parent取脚本所在文件夹，不受运行目录影响。
    output_dir = Path(__file__).resolve().parent / "outputs"
    output_dir.mkdir(parents=True, exist_ok=True)  # 保存前先创建目录，重复运行不因目录存在而报错。
    output_path = output_dir / "test.png"
    fig.savefig(output_path)  # 原课件的核心调用；换扩展名可保存.jpg、.pdf等。
    print("\n===== output_path =====")
    print(output_path)  # 打印生成图片的绝对路径，便于打开查看。
    # 补充用法：fig.savefig(output_path,dpi=200,bbox_inches='tight')可提高像素密度并收紧边界。
    plt.close(fig)  # 此页课件只保存，不弹出图窗。


if __name__ == "__main__":
    main()
