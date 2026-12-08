"""
问题：(c) The function has_duplicates will return True when called with the list, [1, 2, 2, 3], that contains duplicates as shown below.
翻译：(c)如下用含重复元素的列表[1,2,2,3]调用has_duplicates时，该函数返回True。
原试卷页码：3,4,5。

解答上述问题应该掌握的知识：
1、item in seen判断成员是否存在，遇到重复立即return True。
2、append(x)把元素存入列表；return退出函数，循环后return False覆盖无重复及空列表。

答案：T：扫描1、2后seen=[1,2]，再次读2立即返回True。
"""
import numpy as np
import pandas as pd


def main():
    # 只需发现任意一次重复就能判真，所以在seen中找到当前项立即return；没见过才追加，避免把当前项误判为自己的重复。
    def has_duplicates(data):
        seen = []
        for item in data:
            if item in seen: return True
            # 追加是原地修改列表，会被所有指向该列表的引用看到；它返回None，不应把返回值当新列表。
            seen.append(item)
        return False
    print(has_duplicates([1, 2, 2, 3]))
    assert has_duplicates([1, 2, 2, 3])


if __name__ == "__main__":
    main()
