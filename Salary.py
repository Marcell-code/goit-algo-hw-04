from pathlib import Path

file_path = Path("Salary.txt")
def total_salary(file_path):
    total = 0
    count = 0
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                try:
                    salary = line.split(',')[1].strip()
                    total += float(salary)
                    count += 1
                except (IndexError, ValueError):
                        print("No index")
                        continue                   
    except FileNotFoundError:
        print("Error reading file")
    if count != 0:
        average_salary = total / count
    else:
        average_salary = 0
    return total, average_salary

total, average = total_salary("D:\\Projects\\Salary.txt")
print(f"Total Salary: {total}")
print(f"Average Salary: {average}")