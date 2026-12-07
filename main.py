import sys
from pathlib import Path
from colorama import Fore, init

init(autoreset=True)

if len(sys.argv) != 2:
    print("Помилка: вкажіть шлях до директорії")
    sys.exit(1)

directory_path = Path(sys.argv[1])

if not directory_path.exists():
    print("Помилка: вказаний шлях не існує")
    sys.exit(1)

if not directory_path.is_dir():
    print("Помилка: вказаний шлях не є директорією")
    sys.exit(1)

print(f"Шлях до директорії: {directory_path}")
print("Перевірка пройдена успішно!")    
  
def show_directory(path,level=0):
    indent = "  " * level
    try:
        for item in path.iterdir():
            if item.is_dir():
                print(f"{Fore.BLUE}{indent}[DIR] {item.name}")
                show_directory(item, level + 1)
            else:
                print(f"{Fore.GREEN}{indent}[FILE] {item.name}")
    except PermissionError:
        print(f"{Fore.RED}{indent}Помилка доступу до {path.name}")
    except OSError as e:
        print(f"{Fore.RED}{indent}Помилка: {e}")

show_directory(directory_path)            