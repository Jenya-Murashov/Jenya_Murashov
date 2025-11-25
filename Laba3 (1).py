def count_lines_and_chars(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        num_lines = len(lines)
        total_chars = sum(len(line.rstrip('\n')) for line in lines)

        if num_lines > 0:
            avg_line_length = total_chars / num_lines
        else:
            avg_line_length = 0

        print(f'Строк: {num_lines}')
        print(f'Символов: {total_chars}')
        print(f'Средняя длина строки: {avg_line_length:.2f}')
    except FileNotFoundError:
        print('Файл не найден.')
    except Exception as e:
        print(f'Ошибка обработки файла: {e}')


# Пример использования
file_path = input("Введите путь к файлу .txt: ")
count_lines_and_chars(file_path)