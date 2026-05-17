from pathlib import Path
from cat_logic import get_cats_info


def main():
    BASE_DIR = Path(__file__).parent
    path_to_file = BASE_DIR / "cats_info.txt"

    cats_info = get_cats_info(path_to_file)
    print(cats_info)


if __name__ == "__main__":
    main()
