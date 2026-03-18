from pathlib import Path

def get_cats_info(path):
    if path.is_dir():
        print(f"{path} is a directory, not a file")
        return None
    else:
        try:
            cats_list = []
            with open(path,'r',encoding='utf-8') as fh: 
                for item in fh:
                    cat_info = item.strip().split(',')
                    cat_dictionary = {'id': cat_info[0], 'name': cat_info[1], 'age': cat_info[2]}
                    cats_list.append(cat_dictionary)
                return cats_list
        except FileNotFoundError:
            print(f"No such file or directory: {path}")  
            return None         
        except ValueError:
            print(f"File is damaged or contains invalid data: {path}")
            return None
        

if __name__ == '__main__':
    path = Path('cats_file.txt')
    cats_info = get_cats_info(path)
    if cats_info is not None:
        print(cats_info)
