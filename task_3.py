from pathlib import Path
from colorama import Fore
import sys

def demonstrate_dir(path):
    if path.exists():
        if path.is_file():
            print(f'{path} is a file, not a directory')
        else:
            BLUE = Fore.BLUE
            GREEN = Fore.GREEN
            def recurse(current_path, space = 0):
                print(f"{' ' * space}{BLUE}{current_path.name}/")
                ### Items are sorted by alphabetic priority
                items = sorted(current_path.iterdir(), key=lambda item: item.name.casefold())
                for item in items:
                    ### File identification and its terminal transformation
                    if item.is_file() and item.name != '.DS_Store':
                        print(f"{' ' * (space + 4)}{GREEN}{item.name}")
                    ### Directory identification 
                    if item.is_dir():
                        recurse(item, space + 4)
            recurse(path)      
    else:
        print(f'File or directory does not exist: {path}')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python task_3.py /path/to/directory")
    else:
        path = Path(sys.argv[1])
        demonstrate_dir(path)



