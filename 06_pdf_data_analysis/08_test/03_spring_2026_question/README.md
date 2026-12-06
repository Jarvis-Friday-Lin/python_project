# COMP1023 2026春期末试卷逐题解析

9个题目Markdown按题号排列，各有自包含可运行demo.py；原题第3—14页全部覆盖。封面、空白页与第15—22页附录另见00_cover_appendix_translation.md。notes.json共有22项，严格对应原PDF页序，供中文批注PDF生成使用。

实际CSV见data/visits.csv。所有解答均核对官方方案；特别标注Q4(c)题干与官方简答差异、Q9(a)官方第二方案笔误及单元素一维例外。新API说明位于各题答案代码前。演示中的额外测试不属于考试提交函数。

执行：用带numpy和pandas的Python逐个运行 *_demo.py；从任意工作目录运行均可。

附录第16页的完整`np.indices((2,3))`示例单独位于`10_appendix_demo.py`，实际输出形状`(2,2,3)`以及行、列两个索引网格。原题第9(b)的三维禁令仅适用于`pair_dist`，不限制这段附录案例。

运行验证：已使用指定Python，从`/tmp`工作目录逐个执行全部10个demo，全部退出码0；完整输出见`verification.txt`。Q1(d)/(h)/(i)分别按预期捕获UnboundLocalError、ValueError、NameError。

英文原页保留PDF文本层，包括页码和原代码；该PDF的字符定位可能造成`defmain`等粘连。可执行代码恢复正常空格与缩进，内容仍与原题对应。原PDF版面由另行生成的批注PDF左栏保存。
