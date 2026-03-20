def total_salary(path_to_salary):
    try:
        with open(path_to_salary, 'r', encoding='utf-8') as fh:
            total_salary = 0.0
            amount_of_workers = 0
            for item in fh:
                list_workers = item.split(',')
                salary = float(list_workers[1])
                total_salary += salary
                amount_of_workers += 1
            average_salary = total_salary / amount_of_workers if amount_of_workers else 0.0
            return total_salary, average_salary
    except FileNotFoundError:
        print(f"No such file or directory: {path_to_salary}")   
        return None, None    
    except ValueError:
        print(f"File is damaged or contains invalid data: {path_to_salary}")
        return None, None 


if __name__ == '__main__':
    total, average = total_salary("salary_file.txt")
    if total is not None:
        print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")