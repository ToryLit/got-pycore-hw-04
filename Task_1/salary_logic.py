def total_salary(path):
    total = 0
    count = 0
    skiped_line_number = []
    line_count = 0
    try:
        with open(path, "r", encoding="UTF-8") as file:
            for line in file:
                line_count += 1
                line = line.strip()
                if not line:
                    continue
                try:
                    if "," not in line:
                        raise ValueError("Separator "," is absent.")
                    name,salary = line.split(",")

                    name = name.strip()
                    if name.isdigit():
                        raise ValueError("Name cant cant be number")
                    salary_value = float(salary.strip())
                    total += float(salary)
                    count += 1
                except ValueError as ex:
                    print(f"Wrong format in {line_count} line. Fix format: {line}. Error: {ex}")
                    skiped_line_number.append(line_count)
                    continue
        if count == 0:
            return 0, 0
        
        if skiped_line_number:
            print(f"Skiped lines with wrong format: {skiped_line_number}.")

        average = total / count
        return total, average
    
    except FileNotFoundError as ex:
        print(f"File hasn't been found, Error: {ex}")
        return None