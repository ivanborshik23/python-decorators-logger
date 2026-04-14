import os
import datetime

def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            result = old_function(*args, **kwargs)
            timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            log_entry = (f"{timestamp} | Функция: {old_function.__name__} | "
                         f"Аргументы: {args}, {kwargs} | Результат: {result}\n")
            
            with open(path, 'a', encoding='utf-8') as f:
                f.write(log_entry)
                
            return result
        return new_function
    return __logger