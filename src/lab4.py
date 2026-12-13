import csv
import io
import re
from collections import Counter

# === Функції для базових операцій з рядками ===

def find_substring(text, substring):
    """
    Пошук підрядка в тексті.
    Повертає індекс першого входження або -1, якщо підрядок не знайдено.
    """
    return text.find(substring)


def replace_substring(text, old, new):
    """
    Заміна підрядка в тексті.
    """
    return text.replace(old, new)


def split_text(text, delimiter=' '):
    """
    Розділення тексту за роздільником.
    """
    return text.split(delimiter)


def format_string_f(name, age):
    """
    Форматування рядка з використанням f-string.
    Приклад: "Мене звати [name] і мені [age] років."
    """
    return f"Мене звати {name} і мені {age} років."


def format_string_method(name, age):
    """
    Форматування рядка з використанням методу .format().
    Приклад: "Мене звати [name] і мені [age] років."
    """
    return "Мене звати {} і мені {} років.".format(name, age)


# === Функції для роботи з регулярними виразами ===

def extract_emails(text):
    """
    Витяг email адрес з тексту.
    """
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    return re.findall(pattern, text)


def validate_phone_number(number):
    """
    Валідація українського телефонного номера.
    Формат: +380xxxxxxxxx
    """
    pattern = r'^\+380\d{9}$'
    return bool(re.match(pattern, number.strip()))


def extract_hashtags(text):
    """
    Витяг хештегів з тексту.
    """
    return re.findall(r'#\w+', text)


def extract_mentions(text):
    """
    Витяг згадувань користувачів з тексту (напр. @user).
    """
    return re.findall(r'@\w+', text)


# === Функції для аналізу тексту ===

def count_words(text):
    """
    Підрахунок кількості слів у тексті.
    """
    return len(re.findall(r'\b\w+\b', text))


def count_sentences(text):
    """
    Підрахунок кількості речень у тексті.
    """
    sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
    return len(sentences)


def word_frequency(text):
    """
    Підрахунок частоти слів у тексті.
    Повертає об'єкт Counter.
    """
    words = re.findall(r'\b\w+\b', text.lower())
    return Counter(words)


def analyze_text(text):
    """
    Комплексний аналіз тексту.
    Повертає словник з результатами аналізу.
    """
    freq = word_frequency(text)
    return {
        'word_count': count_words(text),
        'sentence_count': count_sentences(text),
        'word_frequency': freq.most_common(5),
        'emails': extract_emails(text),
        'hashtags': extract_hashtags(text),
        'mentions': extract_mentions(text),
    }


def format_analysis_results(results):
    """
    Форматування результатів аналізу для зручного виведення.
    """
    output = "Результати аналізу тексту:\n"
    output += f"Кількість слів: {results.get('word_count', 0)}\n"
    output += f"Кількість речень: {results.get('sentence_count', 0)}\n"

    top_words = results.get('word_frequency', [])
    if top_words:
        words_formatted = ", ".join(f"{word} ({cnt})" for word, cnt in top_words)
    else:
        words_formatted = "немає"
    output += f"Топ-5 найчастіших слів: {words_formatted}\n"

    emails = results.get('emails', [])
    hashtags = results.get('hashtags', [])
    mentions = results.get('mentions', [])

    output += f"Email адреси: {', '.join(emails) if emails else 'не знайдено'}\n"
    output += f"Хештеги: {', '.join(hashtags) if hashtags else 'не знайдено'}\n"
    output += f"Згадування: {', '.join(mentions) if mentions else 'не знайдено'}\n"
    return output


# === Функція для вилучення даних за варіантом ===

def extract_variant_data(text, variant_pattern):
    """
    Вилучає дані з тексту за допомогою патерну, специфічного для варіанту.
    """
    return re.findall(variant_pattern, text)


def parse_csv_data(csv_text):
    """
    Парсинг CSV-рядків на колонки з приведенням числових значень.
    """
    reader = csv.DictReader(io.StringIO(csv_text.strip()))
    parsed = []
    for row in reader:
        item = {}
        for k, v in row.items():
            val = v.strip()
            if val.isdigit():
                item[k.strip()] = int(val)
            else:
                try:
                    item[k.strip()] = float(val)
                except ValueError:
                    item[k.strip()] = val
        parsed.append(item)
    return parsed


# === Головна частина програми ===

def read_file_content(filepath):
    """
    Читає вміст файлу.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Помилка: Файл не знайдено за шляхом {filepath}")
        return None


def main():
    """
    Головна функція, що керує виконанням програми.
    """
    print("Ласкаво просимо до аналізатора тексту!")

    text_filepath = 'src/data/neoterra_text.txt'
    text_to_analyze = read_file_content(text_filepath)
    if not text_to_analyze:
        return

    # Патерн для Варіанту 3 (версії нейромережі, наприклад: NT-Net v5.3)
    variant_3_pattern = r'\b[A-Za-z][A-Za-z0-9-]*\s+v\d+(?:\.\d+)+\b'

    while True:
        try:
            print("\nОберіть опцію:")
            print("1. Аналіз тексту 'NeoTerra 3000'")
            print("2. Валідація телефонного номера")
            print("3. Вилучення даних за варіантом (Варіант 3: версії нейромереж)")
            print("4. Парсинг CSV-даних (Варіант 3)")
            print("5. Вихід")
            choice = input("Ваш вибір: ").strip()

            if choice == '1':
                results = analyze_text(text_to_analyze)
                print(format_analysis_results(results))

            elif choice == '2':
                phone = input("Введіть номер телефону для валідації: ")
                if validate_phone_number(phone):
                    print("Номер телефону валідний.")
                else:
                    print("Номер телефону невалідний.")

            elif choice == '3':
                variant = input("Введіть номер вашого варіанту (1-30) [за замовчуванням 3]: ").strip()
                if variant in ('', '3'):
                    variant_data = extract_variant_data(text_to_analyze, variant_3_pattern)
                    print(f"Знайдені дані (версії нейромереж): {variant_data}")
                else:
                    custom_pattern = input("Введіть регулярний вираз для вашого варіанту: ").strip()
                    if custom_pattern:
                        variant_data = extract_variant_data(text_to_analyze, custom_pattern)
                        print(f"Знайдені дані: {variant_data}")
                    else:
                        print("Патерн не введено.")

            elif choice == '4':
                sample_csv = "model,version,accuracy\nNT-Net,v5.3,96.5\nNeuroCore,v2.1,93.1\n"
                raw_csv = input("Введіть CSV-рядки (через \\n) або натисніть Enter для прикладу: ").strip()
                csv_input = raw_csv.replace("\\n", "\n") if raw_csv else sample_csv
                for row in parse_csv_data(csv_input):
                    print(row)

            elif choice == '5':
                print("Дякуємо за використання аналізатора!")
                break

            else:
                print("Невірний вибір. Спробуйте ще раз.")

        except Exception as e:
            print(f"Виникла помилка: {e}")


if __name__ == '__main__':
    main()
