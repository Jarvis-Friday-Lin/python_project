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

def main() -> None:
    # The following statements are used to read the entire content
    # (with all the newline characters) of "let-it-be.txt".
    input_file = open("let-it-be.txt", 'r')
    article: str = input_file.read()
    input_file.close()
    search_phrase: str = "Let it be"
    count_phrase_appearance(article, search_phrase)

if __name__ == "__main__":
    from contextlib import chdir
    from pathlib import Path
    # 本地运行适配层：保持题目main原样，相对路径从脚本目录解析。
    with chdir(Path(__file__).resolve().parent):
        main()
