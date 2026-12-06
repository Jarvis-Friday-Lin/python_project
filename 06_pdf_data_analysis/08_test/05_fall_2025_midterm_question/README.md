# 2025秋季期中试题：中文翻译、详解与代码

源文件：comp1023-fall-2025-midterm-question.pdf，20页，6大题，100分。本目录为第五套资料。

[打开中文翻译与逐题详解版 PDF（33页）](comp1023-fall-2025-midterm-question-中文翻译与逐题详解版.pdf)。左侧保留原题及可见手写笔记，右侧为大字翻译与推导。新增页是批注续页，页眉与书签始终按原20页定位。

原卷部分手写批注的内部结构不完整，直接拼接会报错。因此新版左侧按高清图像保留原页的可见内容（含红笔），右侧中文仍可搜索和复制；原始文件未修改。可运行代码在下方各题的 `.py` 中，原题文本也保存在 Markdown 内。

**无官方答案；所有结论均独立推导并以自动测试核对。原PDF含用户手写批注，不能当作官方答案或评分标准。** 原始PDF不作修改，原题文本按页完整保存，英文代码及数据不省略；中文逐项解释全部题意与限制。PDF中的可见手写笔记不在文本翻译范围内。

|题号|分数|内容|详解|运行文件|
|---|---:|---|---|---|
|1|10|判断题|[中文详解与完整原题](01_true_false.md)|[可运行演示](01_true_false_demo.py)|
|2|10|分支与循环|[中文详解与完整原题](02_branch_and_loop.md)|[可运行演示](02_branch_and_loop_demo.py)|
|3|18|函数与列表|[中文详解与完整原题](03_functions_and_lists.md)|[可运行演示](03_functions_and_lists_demo.py)|
|4|20|迷你商店系统|[中文详解与完整原题](04_mini_store.md)|[可运行演示](04_mini_store_demo.py)|
|5|26|猜数字游戏|[中文详解与完整原题](05_number_guessing.md)|[可运行演示](05_number_guessing_demo.py)|
|6|16|汽车配件销量|[中文详解与完整原题](06_sales_accessories.md)|[可运行演示](06_sales_accessories_demo.py)|

[封面、规则、附录及空白页](07_appendix_and_cover.md)。[逐页翻译与解析数据](notes.json)共20项，按原PDF页序对应；translations保存非代码英文及中文，notes保存推导。

六个demo均只依赖标准库，可用Python 3.10以上运行。逐个执行python3 文件名即可，Q5默认自动演示与验证；添加--play进入保留的原main交互游戏。demo的测试辅助函数不属于考场答案；第6题三个函数均只有一条return语句。

已明确揭示原题两处歧义：第3题get_primes不能提前停止而漏掉区间后续素数，提前break用于is_prime的因子循环；第5题结束状态定义与给定round失败判断冲突，在process_guess的耗尽分支揭示秘密数并置True，原round/main逻辑保持不变且不重复打印。附录优先级表按原文照录，并说明Python实际比较优先级及幂运算边界。

