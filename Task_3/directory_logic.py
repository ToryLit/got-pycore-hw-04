from colorama import Fore, Style
from pathlib import Path

import colorama

colorama.init()

def list_directory_contect(path: Path, indent: str = ""):
    try:
        for item in sorted(path.iterdir(), key=lambda x: x.name.lower()):
            if item.is_dir():
                print(f"{indent}{Fore.BLUE}{item.name}/{Style.RESET_ALL}")
                list_directory_contect(item, indent + "    ")
            else:
                print(f"{indent}{Fore.GREEN}{item.name}{Style.RESET_ALL}")
    except PermissionError:
        print(f"{indent}{Fore.RED}[Access Denied]{Style.RESET_ALL}")
