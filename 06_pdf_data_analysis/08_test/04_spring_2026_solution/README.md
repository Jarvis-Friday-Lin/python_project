# 2026春季官方答案学习包

9个Markdown逐题保留题卷英文与原始代码、标原卷页码，并包含官方答案与逐项评分译解。q01.py至q09.py可分别运行。q07读取真实data/visits.csv，不使用StringIO。

notes.json共有20项，对应答案PDF的20页。每页translations保留完整来源文本与中文译文，notes补充推导；左侧PDF原代码由主流程保留。Q1补全10小题理由。Q6评分口径冲突、Q9备选解笔误、Q4(c)措辞差异均作明确说明。

考试答案函数与main中的演示检查分开：NumPy限制适用于作答函数，main可用print与断言。OOP不新增题外方法。浮点pair_dist忠实保留官方公式并提示消减误差限制。
