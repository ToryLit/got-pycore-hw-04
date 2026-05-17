from pathlib import Path
from salary_logic import total_salary

def main():
    BASE_DIR = Path(__file__).parent
    path_to_file = BASE_DIR/"salary_file.txt"

    total, average = total_salary(path_to_file)
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")

if __name__ == "__main__":
    main()