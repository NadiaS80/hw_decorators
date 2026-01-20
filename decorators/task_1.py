from datetime import datetime

from functools import wraps
import os


def logger(old_function):
    """
    Decorator that logs function call details to a file.
    Writes call date and time, function name, arguments, and return value.
    """
    @wraps(old_function)
    def new_function(*args, **kwargs):
        result_old_func = old_function(*args, **kwargs)
        with open(r'logs/main.log', 'a') as f:
            f.write(f'Date of calling func: {datetime.now().date()}\n')
            f.write(f'Time of calling func: {str(datetime.now().time())[:8]}\n')
            f.write(f'Name of func: {old_function.__name__}\n')
            f.write(f'Args of func: {args=}, {kwargs=}\n')
            f.write(f'Return result of func: {result_old_func}\n')
            f.write('-' * 30)
            f.write('\n')
        return result_old_func
    return new_function


def test_1():

    path = r'logs/main.log'
    if os.path.exists(path):
        os.remove(path)

    @logger
    def hello_world():
        return 'Hello World'

    @logger
    def summator(a, b=0):
        return a + b

    @logger
    def div(a, b):
        return a / b

    assert 'Hello World' == hello_world(), "Функция возвращает 'Hello World'"
    result = summator(2, 2)
    assert isinstance(result, int), 'Должно вернуться целое число'
    assert result == 4, '2 + 2 = 4'
    result = div(6, 2)
    assert result == 3, '6 / 2 = 3'
    
    assert os.path.exists(path), 'файл main.log должен существовать'

    summator(4.3, b=2.2)
    summator(a=0, b=0)

    with open(path) as log_file:
        log_file_content = log_file.read()

    assert 'summator' in log_file_content, 'должно записаться имя функции'
    for item in (4.3, 2.2, 6.5):
        assert str(item) in log_file_content, f'{item} должен быть записан в файл'