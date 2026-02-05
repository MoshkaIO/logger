from datetime import datetime
import re


# технические функции логгера
def today_str():
    """
    Возвращает текущую дату
    :return (str): Текущая дата в формате "%d.%m.%Y"
    """
    now = datetime.now()
    return now.strftime("%d.%m.%Y")
    # return f"{now.day}.{now.month}.{now.year}"


def time_str():
    """
        Возвращает текущее время
        :return (str): Текущее время в формате "%H-%M"
    """
    now = datetime.now()
    return now.strftime("%H-%M")
    #return f"{now.hour}-{now.minute}"


def check_format_1(content):
    """
    Проверяет соответствие строки регулярному выражению r'\(\d+\.\d+\) \d\d\.\d\d\.\d{4} \d\d-\d\d.*'

    :param content: Строка для проверки
    :return (bool): Результат проверки
    """
    return re.search(r'\(\d+\.\d+\) \d\d\.\d\d\.\d{4} \d\d-\d\d.*', content)


def check_format_2(content):
    """
    Проверяет соответствие строки регулярному выражению r'\(\d+\.\d+\).*'

    :param content: Строка для проверки
    :return (bool): Результат проверки
    """
    return re.search(r'\(\d+\.\d+\).*', content)


def find_launch_num(filename):
    """
    Находит номер запуска по имени файла
    :param filename (str): имя файла
    :return (int): номер запуска
    """
    return int(re.findall(r'\d+', filename)[1])

def find_launch_day(filename):
    """
    Находит день запуска по имени файла
    :param filename (str): имя файла
    :return (int): день запуска
    """
    return int(re.findall(r'\d+', filename)[0])

def find_launch_date(filename):
    """
    Находит дату запуска по имени файла
    :param filename (str): имя файла
    :return (str): дату запуска
    """
    return re.search(r'\d\d\.\d\d\.\d{4}', filename)[0]


def checkType(object, need_type):
    """
    Проверяет, принадлежит ли объект к нужному типу.

    Аргументы:
        :param object (__obj): Проверяемый объект
        :param need_type: Нужный тип/свойство
        :param object_name: Имя объекта, которое отобразится в исключении
    Возвращаемое значение:
        :return (bool): Результат проверки

    Если объект не принадлежит к нужному типу, то будет вызвано исключение
    """
    if need_type == callable:
        if not callable(object):
            return False
    elif not isinstance(object, need_type):
        return False
    return True


def custom_sep_1():
    """
    Возвращает строку-разделитель
    :return (str): строка-разделитель
    """
    return "\n\n//////////////////////////////\n\n"


def find_checker(checker_name):
    """
    Ищет checker по имени

        :param checker_name (str): Название checker-
        :return (calleble): Найденный checker
    """
    match checker_name: #ищет нужный checker из нескольких возможных (мне стоит заготовить несколько)
        case "checker1":
            return check_format_1
        case _:  # default
            return check_format_1


def log_path_define(self, log_path):
    """
    Устанавливает значение полю log_path

        :param self (class LogModule): объект логгера
        :param log_path: путь к файлу лога
        :return: None
    """
    if log_path is None:
        if isinstance(self.config, dict):
            if "log_path" in self.config:
                self.log_path = self.config["log_path"]
            else:
                raise ValueError("Ошибка: log_path должен быть задан (через конфиг либо парамтером)")
        elif isinstance(self.config, str):  # дополнительная опция
            self.log_path = self.config


def checker_define(self, checker):
    """
    Устанавливает значение полю checker

        :param self (class LogModule): объект логгера
        :param checker (calleble): Приоритетное значение checker
        :return: None
    """
    self.checker = defineValue(self.config, "checker", checker, find_checker("default"))


def config_writer_define(self, config_writer):
    """
    Устанавливает значению полю config_writer

        :param self (class LogModule): объект логгера
        :param config_writer (calleble): Приоритетное значение config_writer
        :return: None
    """
    self.config_writer = defineValue(self.config, "config_writer",config_writer, self.default_config_writer)


def header_writer_define(self, header_writer):
    """
    Устанавливает значению полю header_writer

        :param self (class LogModule): Объект логгера
        :param header_writer (calleble): Приоритетное значение header_writer
        :return: None
    """
    self.header_writer = defineValue(self.config, "header_writer",  header_writer, self.default_header_writer)


def writer_define(self, writer):
    """
    Устанавливает значению полю writer

        :param self (class LogModule): Объект логгера
        :param writer (calleble): Приоритетное значение writer
        :return: None
    """
    self.writer = defineValue(self.config, "writer", writer, self.default_writer)


def sep_define(self, sep):
    """
    Устанавливает значению полю sep

        :param self (class LogModule): Объект логгера
        :param sep (calleble): Приоритетное значение sep
        :return: None
    """
    self.sep=defineValue(self.config, "sep", sep, self.default_sep)


def name_comment_define(self, name_comment):
    """
    Устанавливает значению полю name_comment

        :param self (class LogModule): Объект логгера
        :param name_comment (calleble): Приоритетное значение name_comment
        :return: None
    """
    self.name_comment=defineValue(self.config, "name_comment", name_comment, self.default_name_comment())

def defineValue(config, obj_name, prior_value, default):
    """
    Возвращает наиболее приоритетное значение
    prior_value > config[obj_name] > default

        :param config (dict): Конфиг
        :param obj_name (str): Ключ к значению из конфига
        :param prior_value (?): Приоритетное значение
        :param default (?): Значение по умолчанию
        :return (?): Наиболее приоритетное значение
    """
    if prior_value is None: # Если None, значит не задано
        if isinstance(config, dict):
            if obj_name in config:
                return config[obj_name]
            else:
                return default
        else:
            return default
    else:
        return prior_value

# log_path, checker, config_writer, header_writer, writer, sep, name_comment
def raise_type_error(object, need_type, object_name="Объект"):
    """
    Формирует сообщение о неправильном типе объекта и вызывает исключение с ним

        :param object (_obj): Объект
        :param need_type (type): Ожидаемый тип
        :param object_name (str): Имя объекта
        :return: None
    """
    raise TypeError(f"{object_name} ({object}) является {type(object)}, а должен быть {need_type}")


def check_log_path(log_path):
    """
    Проверяет, соответствует ли log_path требованиям
    (имеет тип str)
    """
    if not checkType(log_path, str):
        raise_type_error(log_path, str, "log_path")


def check_checker(checker):
    """
    Проверяет, соответствует ли checker требованиям
    (имеет тип callable)
    """
    if not checkType(checker, callable):
        raise_type_error(checker, callable, "checker")


def check_config_writer(config_writer):
    """
    Проверяет, соответствует ли config_writer требованиям
    (имеет тип callable)
    """
    if not checkType(config_writer, callable):
        raise_type_error(config_writer, callable, "config_writer")


def check_header_writer(header_writer):
    """
    Проверяет, соответствует ли header_writer требованиям
    (имеет тип callable)

        :return (callable):  Присвоенное значение
    """
    if not checkType(header_writer, callable):
        raise_type_error(header_writer, callable, "header_writer")


def check_writer(writer):
    """
    Проверяет, соответствует ли writer требованиям
    (имеет тип callable)
    """
    if not checkType(writer, callable):
        raise_type_error(writer, callable, "writer")


def check_sep(sep):
    """
    Проверяет, соответствует ли sep требованиям
    (имеет тип callable)
    """
    if not checkType(sep, callable) and not checkType(sep,str):
        raise_type_error(sep, "callable / str ", "sep")


def check_name_comment(name_comment):
    """
    Проверяет, соответствует ли name_comment требованиям
    (имеет тип callable)
    """
    if not checkType(name_comment, callable) and not checkType(name_comment, str):
        raise_type_error(name_comment, "callable / str ", "name_comment")


def custom_config_writer(self=None, sep=None, log_file_path=None, config=None):
    """
    Пример пользовательской функции записи конфигурации в лог

        :param self (class LogModule): объект логгера
        :param sep (calleble): Функцию, возвращающая разделитель
        :param log_file_path (str): Путь к файлу лога
        :param config (dict): Конфиг
        :return: None
    """
    if log_file_path is None:
        log_file_path = self.log_file_path
    if config is None:
        config = self.config
    if sep is None:
        sep = self.sep

    with open(log_file_path, 'a', encoding='utf-8') as f:
        for item in config.keys():
            f.write(f"\"{item}\"=\"{config[item]}\"\n")
        f.write(self.get_sep_str())


def custom_header_writer(self=None, sep=None, log_file_path=None, content=None):
    """
    Пример пользовательской функции записи заголовка в лог

        :param self (class LogModule): объект логгера
        :param sep (calleble): Функцию, возвращающая разделитель
        :param log_file_path (str): Путь к файлу лога
        :param content(str): Строка для записи в заголовок
        :return: None
    """
    if log_file_path is None:
        log_file_path = self.log_file_path
    if content is None:
        content = self.log_name
    if sep is None:
        sep = self.sep

    with open(log_file_path, 'a', encoding='utf-8') as f:
        f.write(f"{content}{self.get_sep_str()}")
    return