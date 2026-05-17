import sys
from pathlib import Path
from colorama import Fore, Style
from directory_logic import list_directory_contect

def main():
    if len(sys.argv) < 2:
        print(f"{Fore.YELLOW}Please enter path to dir as argument.{Style.RESET_ALL}")
        return
    root_path = Path(sys.argv[1])
    if not root_path.exists():
        print(f"{Fore.RED}Error: Path '{root_path}' isnt available.{Style.RESET_ALL}")
        return
    if not root_path.is_dir():
        print(f"{Fore.RED}Error: '{root_path}' isnt dir.{Style.RESET_ALL}")
        return
    
    print(f"{Fore.CYAN}Dir structure: {root_path.absolute()}{Style.RESET_ALL}")
    list_directory_contect(root_path)

if __name__ == "__main__":
    main()