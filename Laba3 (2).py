with open('log.txt', 'w', encoding='utf-8') as f:
    f.write("""INFO application started
WARNING some issue
ERROR connection failed
DEBUG processing data
ERROR timeout exceeded""")


def find_error_lines(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        # Перебираем каждую строку с её индексом
        for idx, line in enumerate(lines, start=1):
            if "ERROR" in line:
                print(f"[{idx}] {line.strip()}")

    except FileNotFoundError:
        print("Файл не найден.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

find_error_lines("log.txt")