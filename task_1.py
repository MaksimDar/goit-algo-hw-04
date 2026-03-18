from pathlib import Path

def total_salary(path_to_salary):
      
    if path_to_salary.is_dir():
        print(f"{path_to_salary} is a directory, not a file")
        return None, None
    else:
        try:
            with open(path_to_salary, 'r', encoding='utf-8') as fh:
                total_salary = 0
                amount_of_workers = 0
                for item in fh:
                    list_workers = item.split(',')
                    salary = int(list_workers[1])
                    total_salary += salary
                    amount_of_workers += 1
                average_salary = total_salary // amount_of_workers
                return total_salary, average_salary
        except FileNotFoundError:
                print(f"No such file or directory: {path_to_salary}")   
                return None, None    
        except ValueError:
            print(f"File is damaged or contains invalid data: {path_to_salary}")
            return None, None 


if __name__ == '__main__':
    path = Path("salary_file.txt")
    total, average = total_salary(path)
    if total is not None:
        print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")