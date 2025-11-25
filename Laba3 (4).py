
import os

#директория
directory = 'texts/'

#итоговый файл
output_filename = 'merged.txt'

#проверка наличия директории
if not os.path.exists(directory):
    os.makedirs(directory)
    print(f"Дирeктория '{directory}' создана.")

#создаем пару тестовых файлов, если их нет
test_files = ['file1.txt', 'file2.txt']
for test_file in test_files:
    filepath = os.path.join(directory, test_file)
    if not os.path.exists(filepath):
        with open(filepath, 'w', encoding='utf-8') as new_file:
            new_file.write(f"Тестовый файл {test_file}\nТут текст большой")
#сбор списка файлов
files = sorted([filename for filename in os.listdir(directory) if filename.endswith('.txt')])

#если файлов нет, выводим предупреждение
if not files:
    print("Нет текстовых файлов в директории!")
else:
    #открываем выходной файл для записи
    with open(output_filename, 'w', encoding='utf-8') as outfile:
        for filename in files:
            filepath = os.path.join(directory, filename)
            with open(filepath, 'r', encoding='utf-8') as infile:
                #копируем содержимое текущего файла в итоговый файл
                for line in infile:
                    outfile.write(line)

            #после каждого файла пишем разделитель
            outfile.write("\n")

    print(f"Все файлы объединены в {output_filename}")