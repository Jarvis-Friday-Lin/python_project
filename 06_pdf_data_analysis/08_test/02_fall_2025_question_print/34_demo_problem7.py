"""
问题（English）：
[13 points] Count the phrase "let it be" case-insensitively in the supplied song. There are 5 errors in count_phrase_appearance (lines 1–18). For each give the line number, reason and a one-line fix. Do not add or remove lines, or modify main. Paragraphs are separated by two newline characters; punctuation is removed.

翻译：
对题给歌词按段统计let it be，忽略大小写。函数1—18行五处错，逐个写行号、原因、一行修正；不得增删行或改main。文件八段以双换行分隔，标点已删除。

解答上述问题应该掌握的知识：
1、map转换元素、filter只筛选；split()按连续空白，split(" ")仅按空格；==比较内容，is比较身份；+=累计；dict.values()才是次数。

答案及为什么：
第3行filter改map；第9行paragraph.split()；第13行is改==；第14行=1改+=1；第17行keys改values。各段2,5,2,5,5,5,2,10，总计36。
"""
from contextlib import chdir
from pathlib import Path

def count_phrase_appearance(article: str, phrase: str) -> None:
    appearance_dict: dict[int, int] = {}
    phrase_tokens: list[str] = list(map(lambda x: x.lower(), phrase.split(" ")))
    article_by_paragraphs: list[str] = article.split("\n\n")
    paragraph_number: int = 0
    for paragraph in article_by_paragraphs:
        paragraph_number += 1
        appearance_dict[paragraph_number] = 0
        text_tokens: list[str] = paragraph.split()
        for i in range(0, len(text_tokens)):
            window: list[str] = [text for text in text_tokens[i:i+len(phrase_tokens)]]
            window_lower: list[str] = list(map(lambda x: x.lower(), window))
            if window_lower == phrase_tokens:
                appearance_dict[paragraph_number] += 1
    for key, value in appearance_dict.items():
        print(f"Paragraph {key}: the phrase appears {value} time(s).")
    total_count = sum(appearance_dict.values())
    print(f"In total, the phrase appears {total_count} time(s).")

def original_main() -> None:
    # The following statements are used to read the entire content
    # (with all the newline characters) of "let-it-be.txt".
    input_file = open("let-it-be.txt", 'r')
    article: str = input_file.read()
    input_file.close()
    search_phrase: str = "Let it be"
    count_phrase_appearance(article, search_phrase)

def main():
    # 还原题目操作；预期错误在此安全捕获。
    with chdir(Path(__file__).resolve().parent):
        original_main()

def demo01():
    # 分解新知识并使用另一组输入对照，不属于受限作答主体。
    phrase=["let","it","be"]
    print(list(filter(lambda x:x.lower(),["Let","IT"])))
    print(list(map(lambda x:x.lower(),["Let","IT"])))
    print("let\nit be".split(" "))
    print("let\nit be".split())
    print(["let","it","be"]==phrase,["let","it","be"] is phrase)
    count_phrase_appearance("LET it be let\nit be\n\nno match", "Let it be")

if __name__ == "__main__":
    main()
    print("-" * 30)
    demo01()
