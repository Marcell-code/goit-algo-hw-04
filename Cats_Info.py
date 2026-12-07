from pathlib import Path

file_path = Path("cats_info.txt")

def get_cats_info(file_path):
    cats_info = []
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                try:
                    cat_id, name, age = line.split(',')
                    cats_info.append({'id': cat_id.strip(), 'name': name.strip(), 'age': age.strip()})
                except (ValueError, IndexError):
                    print("Помилка при обробці рядка")
                    continue
    except FileNotFoundError:
        print("Помилка читання файлу або файл не знайдено")
    return cats_info


cat_info_list = get_cats_info("D:\\Projects\\cats_info.txt")
print(*cat_info_list, sep='\n')