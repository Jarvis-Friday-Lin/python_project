"""
问题（English）：
The following code attempts to store coordinates in a dictionary but crashes: 1 locations={}; 2 home_coords=[22,114]; 4 locations[home_coords]="Home"; 6 print(locations). What can you do to fix the error while preserving the logic of the code? Explain briefly.

翻译：
字典保存坐标，第2行使用列表[22,114]，第4行把该列表作键。保持逻辑如何修复？

解答上述问题应该掌握的知识：
1、字典键需要稳定哈希值；list不能作键，tuple各项都可哈希时可作键。
2、错误发生于实际插入键时，创建列表本身合法。

答案及为什么：
将home_coords改为(22,114)，整数tuple可哈希。
"""


def main():
    # 坐标仍需保留两个数，只把外层列表换成元组即可成为可哈希键，不能简单丢掉一个坐标。
    locations = {}
    home_coords = [22, 114]
    try:
        locations[home_coords] = "Home"
    except TypeError as error:
        print("line 4", type(error).__name__, error)
    home_coords = (22, 114)
    locations[home_coords] = "Home"
    print(locations)


if __name__ == "__main__":
    main()
