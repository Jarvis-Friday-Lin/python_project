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
    # 还原题目操作；预期错误在此安全捕获。
    locations = {}
    home_coords = [22, 114]
    try:
        locations[home_coords] = "Home"
    except TypeError as error:
        print("line 4", type(error).__name__, error)
    home_coords = (22, 114)
    locations[home_coords] = "Home"
    print(locations)

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    coords = [3, 4]
    key = tuple(coords)
    lookup = {key: "point"}
    coords[0] = 9
    print(lookup, coords) # 转换后的键不随原列表变化

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
