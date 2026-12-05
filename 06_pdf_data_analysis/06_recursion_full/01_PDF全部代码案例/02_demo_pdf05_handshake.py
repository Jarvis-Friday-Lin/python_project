"""PDF 第 5 页正文 handshake.py：用原来的人数推导增加一人后的握手数。"""


# n: int 表示人数预期为整数，-> int 表示返回整数；类型提示不会自动验证输入。
def handshake(n: int) -> int:
    # 0 人或 1 人没有其他人可握手，能直接回答，不再调用自己。
    if n <= 1:
        return 0
    # 先算原来 n-1 人的次数，再加新人和他们握手的 n-1 次。
    # 子调用返回后才执行加法；本层的 n 不会被子调用覆盖。
    return handshake(n - 1) + (n - 1)


def main() -> None:
    # range(5) 依次提供 0、1、2、3、4，与 PDF 输出范围一致。
    for i in range(5):
        print(f"\n===== handshake({i}) =====")
        print(f"{i} 人：{handshake(i)} 次握手")
    assert [handshake(i) for i in range(5)] == [0, 0, 1, 3, 6]


# 直接运行才执行 main，被其他文件导入时不自动展示结果。
if __name__ == "__main__":
    main()
