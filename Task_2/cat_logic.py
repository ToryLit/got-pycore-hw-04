def get_cats_info(path):
    cats_list = []
    line_count = 0
    try:
        with open(path, "r", encoding="UTF-8") as file:
            for line in file:
                line_count += 1
                line = line.strip()
                if not line:
                    continue
                try:
                    cat_id, name, age = line.split(",")
                    cats_list.append({"id": cat_id, "name": name, "age": age})
                except ValueError as ex:
                    print(f"Format error in line {line_count}: {line}. Error: {ex}")
                    continue
        return cats_list
    except FileNotFoundError as ex:
        print(f"File hasnt been found. Error: {ex}")
        return []
