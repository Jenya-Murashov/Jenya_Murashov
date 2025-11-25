#создаем основной файл article.txt
with open('article.txt', 'w', encoding='utf-8') as f:
    f.write("""Это первый абзац статьи.


А вот второй абзац,


И третий абзац тоже интересный!""")

#функция для разделения текста на абзацы
def split_into_paragraphs(input_file):
    with open(input_file, 'r', encoding='utf-8') as file:
        content = file.read().split("\n\n")

    #проходим по каждому абзацу и сохраняем в отдельный файл
    for i, paragraph in enumerate(content):
        filename = f"part_{i + 1}.txt"
        with open(filename, 'w', encoding='utf-8') as output_file:
            output_file.write(paragraph.strip())

    #сообщение о результатах
    print("Файлы созданы:")
    for i in range(1, len(content)+1):
        print(f"part_{i}.txt")

split_into_paragraphs('article.txt')