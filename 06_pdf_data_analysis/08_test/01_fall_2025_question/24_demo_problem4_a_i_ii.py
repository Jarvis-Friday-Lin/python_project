"""
问题（English）：
[1 point] Based on all the examples above, identify the purpose of the secret function.

翻译：
根据四个例子识别secret函数用途。它依次执行x=x+y、y=x-y、x=x-y。

解答上述问题应该掌握的知识：
1、用原值a,b代入：a+b→a→b，因此最终(b,a)；Python常用x,y=y,x直接交换引用。

答案及为什么：
交换两个整数。
"""


# 先令x保存原两数之和，再减去原y恢复原x，最后减去恢复的原x得到原y，所以交换不依赖第三变量。
def secret(x, y):
    x = x + y
    y = x - y
    x = x - y
    return x, y

def main():
    print(secret(101,-101))
    print("交换两个整数")


if __name__ == "__main__":
    main()
