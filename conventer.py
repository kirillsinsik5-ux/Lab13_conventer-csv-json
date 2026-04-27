import csv
import json
import os

# ==================== ЧАСТЬ 2: CSV → JSON ====================

def csv_to_json(csv_filename, json_filename):
    """
    Преобразует CSV файл в JSON файл.
    """
    data = []
    try:
        with open(csv_filename, 'r', encoding='utf-8') as csv_file:
            csv_reader = csv.DictReader(csv_file)
            for row in csv_reader:
                for key in row:
                    if row[key].replace('.', '').isdigit():
                        if '.' in row[key]:
                            row[key] = float(row[key])
                        else:
                            row[key] = int(row[key])
                data.append(row)
        
        with open(json_filename, 'w', encoding='utf-8') as json_file:
            json.dump(data, json_file, ensure_ascii=False, indent=4)
        
        print(f"✅ Успешно преобразовано: {csv_filename} → {json_filename}")
        print(f"   Записей: {len(data)}")
        return True
    except FileNotFoundError:
        print(f"❌ Ошибка: файл {csv_filename} не найден")
        return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False


def students_csv_to_json(csv_filename, json_filename):
    """
    Читает CSV со студентами и преобразует в JSON с вычисляемыми полями.
    """
    students = []
    try:
        with open(csv_filename, 'r', encoding='utf-8') as csv_file:
            csv_reader = csv.DictReader(csv_file)
            for row in csv_reader:
                avg_score = float(row['Средний_балл'])
                student = {
                    "full_name": f"{row['Имя']} {row['Фамилия']}",
                    "group": row['Группа'],
                    "age": int(row['Возраст']),
                    "average_score": avg_score,
                    "status": "отличник" if avg_score >= 4.5 else "хорошист" if avg_score >= 3.5 else "нужно учиться"
                }
                students.append(student)
        
        with open(json_filename, 'w', encoding='utf-8') as json_file:
            json.dump(students, json_file, ensure_ascii=False, indent=4)
        
        print(f"✅ Конвертация завершена!")
        for s in students:
            print(f"   {s['full_name']}: {s['status']}")
        return True
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False


# ==================== ЧАСТЬ 3: JSON → CSV ====================

def json_to_csv(json_filename, csv_filename):
    """
    Преобразует JSON файл в CSV файл.
    """
    try:
        with open(json_filename, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)
        
        if not data:
            print("❌ JSON файл пуст")
            return False
        
        headers = list(data[0].keys())
        
        with open(csv_filename, 'w', encoding='utf-8', newline='') as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(data)
        
        print(f"✅ Успешно преобразовано: {json_filename} → {csv_filename}")
        print(f"   Записей: {len(data)}")
        return True
    except FileNotFoundError:
        print(f"❌ Ошибка: файл {json_filename} не найден")
        return False
    except json.JSONDecodeError:
        print(f"❌ Ошибка: файл {json_filename} содержит некорректный JSON")
        return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False


def products_json_to_csv(json_filename, csv_filename):
    """
    Читает JSON с товарами и преобразует в CSV с вычисляемыми полями.
    """
    try:
        with open(json_filename, 'r', encoding='utf-8') as json_file:
            products = json.load(json_file)
        
        enhanced_products = []
        for product in products:
            enhanced = {
                "ID": product['id'],
                "Название": product['name'],
                "Цена": product['price'],
                "Количество": product['quantity'],
                "Общая_стоимость": product['price'] * product['quantity'],
                "Категория": "Электроника" if product['price'] > 10000 else "Аксессуары"
            }
            enhanced_products.append(enhanced)
        
        with open(csv_filename, 'w', encoding='utf-8', newline='') as csv_file:
            headers = ["ID", "Название", "Цена", "Количество", "Общая_стоимость", "Категория"]
            writer = csv.DictWriter(csv_file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(enhanced_products)
        
        print(f"✅ Конвертация завершена!")
        for p in enhanced_products:
            print(f"   {p['Название']}: {p['Общая_стоимость']} руб. ({p['Категория']})")
        return True
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False


# ==================== ЧАСТЬ 4: Универсальный конвертер ====================

def read_csv_as_dicts(filename):
    """Читает CSV и возвращает список словарей."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    except Exception as e:
        print(f"Ошибка чтения CSV: {e}")
        return None


def read_json_as_dicts(filename):
    """Читает JSON и возвращает список словарей."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            elif isinstance(data, dict):
                return [data]
            else:
                return None
    except Exception as e:
        print(f"Ошибка чтения JSON: {e}")
        return None


def save_as_csv(data, filename):
    """Сохраняет список словарей в CSV."""
    if not data:
        print("Нет данных для сохранения")
        return False
    try:
        headers = list(data[0].keys())
        with open(filename, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(data)
        print(f"✅ Сохранено в {filename} ({len(data)} записей)")
        return True
    except Exception as e:
        print(f"Ошибка сохранения CSV: {e}")
        return False


def save_as_json(data, filename):
    """Сохраняет список словарей в JSON."""
    if not data:
        print("Нет данных для сохранения")
        return False
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        print(f"✅ Сохранено в {filename} ({len(data)} записей)")
        return True
    except Exception as e:
        print(f"Ошибка сохранения JSON: {e}")
        return False


def convert_numbers(data):
    """Преобразует строки в числа, где это возможно."""
    for row in data:
        for key, value in row.items():
            if isinstance(value, str):
                if value.replace('.', '').replace('-', '').isdigit():
                    if '.' in value:
                        row[key] = float(value)
                    else:
                        row[key] = int(value)
    return data


def show_data_preview(data, title="Данные"):
    """Показывает предпросмотр данных."""
    if not data:
        print("Нет данных")
        return
    print(f"\n📊 {title} (всего: {len(data)} записей)")
    print("-" * 50)
    headers = list(data[0].keys())
    print("Поля:", ", ".join(headers))
    print("\nПервые 5 записей:")
    for i, row in enumerate(data[:5], 1):
        print(f"   {i}. {row}")
    if len(data) > 5:
        print(f"   ... и еще {len(data) - 5} записей")


# ==================== ЧАСТЬ 5: Дополнительные функции ====================

def filter_data(data, field, value):
    """
    Фильтрует данные по значению поля.
    """
    return [row for row in data if str(row.get(field, '')).lower() == str(value).lower()]


def sort_data(data, field, reverse=False):
    """
    Сортирует данные по указанному полю.
    """
    return sorted(data, key=lambda x: x.get(field, ''), reverse=reverse)


def add_filter_sort_options(data):
    """Добавляет возможность фильтрации и сортировки в меню."""
    if not data:
        print("Нет загруженных данных")
        return data
    
    print("\n--- Фильтрация и сортировка ---")
    print("1. Фильтровать по полю")
    print("2. Сортировать по полю")
    print("3. Вернуться без изменений")
    
    choice = input("Выберите действие: ")
    
    if choice == "1":
        print("Доступные поля:", ", ".join(list(data[0].keys())))
        field = input("Введите имя поля: ")
        value = input("Введите значение для фильтрации: ")
        filtered = filter_data(data, field, value)
        print(f"Найдено записей: {len(filtered)}")
        show_data_preview(filtered, "Отфильтрованные данные")
        if input("Сохранить отфильтрованные данные? (д/н): ").lower() == 'д':
            return filtered
    elif choice == "2":
        print("Доступные поля:", ", ".join(list(data[0].keys())))
        field = input("Введите имя поля для сортировки: ")
        reverse = input("По убыванию? (д/н): ").lower() == 'д'
        sorted_data_result = sort_data(data, field, reverse)
        show_data_preview(sorted_data_result, "Отсортированные данные")
        if input("Сохранить отсортированные данные? (д/н): ").lower() == 'д':
            return sorted_data_result
    
    return data


def main():
    print("=" * 50)
    print("🔄 КОНВЕРТЕР ДАННЫХ CSV ↔ JSON")
    print("=" * 50)
    
    data = None
    current_file = None
    
    while True:
        print("\n" + "-" * 40)
        if current_file:
            print(f"📁 Текущие данные: {current_file} ({len(data) if data else 0} записей)")
        print("-" * 40)
        print("1. Загрузить CSV файл")
        print("2. Загрузить JSON файл")
        print("3. Показать данные")
        print("4. Преобразовать типы (строки → числа)")
        print("5. Фильтрация и сортировка")
        print("6. Сохранить как CSV")
        print("7. Сохранить как JSON")
        print("0. Выход")
        
        choice = input("\nВыберите действие: ")
        
        if choice == "0":
            print("До свидания!")
            break
        elif choice == "1":
            filename = input("Введите имя CSV файла: ").strip()
            data = read_csv_as_dicts(filename)
            if data:
                current_file = filename
                convert_numbers(data)
                show_data_preview(data, f"CSV: {filename}")
        elif choice == "2":
            filename = input("Введите имя JSON файла: ").strip()
            data = read_json_as_dicts(filename)
            if data:
                current_file = filename
                convert_numbers(data)
                show_data_preview(data, f"JSON: {filename}")
        elif choice == "3":
            if data:
                show_data_preview(data)
            else:
                print("Нет загруженных данных")
        elif choice == "4":
            if data:
                data = convert_numbers(data)
                print("✅ Типы данных преобразованы")
                show_data_preview(data)
            else:
                print("Нет загруженных данных")
        elif choice == "5":
            if data:
                data = add_filter_sort_options(data)
            else:
                print("Нет загруженных данных")
        elif choice == "6":
            if data:
                filename = input("Введите имя CSV файла для сохранения: ").strip()
                save_as_csv(data, filename)
            else:
                print("Нет данных для сохранения")
        elif choice == "7":
            if data:
                filename = input("Введите имя JSON файла для сохранения: ").strip()
                save_as_json(data, filename)
            else:
                print("Нет данных для сохранения")
        else:
            print("Неверный выбор!")


# ==================== Запуск всех тестов ====================

def run_all_tests():
    """Запускает все тестовые конвертации."""
    print("\n" + "=" * 60)
    print("🧪 ЗАПУСК ВСЕХ ТЕСТОВ")
    print("=" * 60)
    
    print("\n--- Часть 2.1: Простой конвертер CSV → JSON ---")
    csv_to_json("students.csv", "students.json")
    
    print("\n--- Часть 2.2: Конвертер с преобразованием (студенты) ---")
    students_csv_to_json("students.csv", "students_enhanced.json")
    
    print("\n--- Часть 3.1: Простой конвертер JSON → CSV ---")
    json_to_csv("products.json", "products.csv")
    
    print("\n--- Часть 3.2: Конвертер с преобразованием (товары) ---")
    products_json_to_csv("products.json", "products_enhanced.csv")
    
    print("\n" + "=" * 60)
    print("✅ Все тесты завершены!")
    print("=" * 60)


if __name__ == "__main__":
    # Сначала создаем исходные файлы
    print("📁 Убедитесь, что файлы students.csv и products.json созданы в текущей папке")
    
    # Запускаем все тесты
    run_all_tests()
    
    # Затем запускаем интерактивный режим
    print("\n" + "=" * 60)
    input("Нажмите Enter для запуска интерактивного режима...")
    print("\n")
    main()