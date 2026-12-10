"""原案例：原 PDF 第 10 页，元组内部的对象可能可变。
翻译：元组中的每个元素都是 Circle（圆）对象。
虽然不能在元组中添加、删除或替换圆对象，但圆对象自身可变，所以可以修改它的半径。
原文称元组元素不可变，但又可以包含列表等可变对象。
后续将详细讨论对象。
知识：勘误：不能笼统说元组元素不可变；准确说法是元组保存的对象引用不能替换，对象自身仍可能变化。
答案：各表达式的具体计算结果见行末输出注释；故意错误的答案为其捕获的异常类型。"""

# 例题说明：元组内部的对象可能可变；以下保留原片段并提供可运行上下文。
class Circle:
    def __init__(self, radius: float) -> None:
        self.radius: float = radius
    def setRadius(self, radius: float) -> None:
        self.radius = radius
    def getRadius(self) -> float:
        return self.radius
circles: tuple[Circle, ...] = (Circle(2), Circle(4), Circle(7))
# 参数 30 是新半径；修改圆对象而非替换元组元素
circles[0].setRadius(30)
print('\n===== circles[0].getRadius() =====')  # 输出：当前表达式标题
print(circles[0].getRadius())  # 输出：30
