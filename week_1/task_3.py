"""
Программа, для фильтрации списка задач
"""

from datetime import datetime

INVALID_DATE_MARKER = "9999-99-99"

def check_key_task(task):
    """Функция для проверки наличия ключей в задаче.

    Принимает 1 аргумент - задачу
    Возвращает строку

    Функция написана для использования в конструкции match/case
    """
    if type(task) is not dict or "name" not in task:
        return "incorrect_task"
    elif "name" in task and "status" in task and "date" in task:
        return "full_task"
    elif "status" not in task and "date" not in task:
        return "task_not_status_date"
    elif "name" in task and "date" in task and "status" not in task:
        return "task_not_status"
    elif "name" in task and "status" in task and "date" not in task:
        return "task_not_date"


def validate_date(task):
    """Функция для проверка корректности даты

    Принимает 1 аргумент - задачу в формате словаре
    Возвращает строку, дату в формате YYYY-MM-DD

    Если аргумент по какой то причине, не является словарем, или дата не подходит под
    формат, то возвращается 9999-99-99
    С помощью функции strptime() из библиотеки datetime мы получаем корректную дату
    """

    format_time = [
        "%d.%m.%Y",
        "%Y.%m.%d",
        "%Y-%m-%d",
        "%d-%m-%Y",
    ]

    for d in format_time:
        try:
            return datetime.strptime(task["date"], d).strftime("%Y-%m-%d")
        except (TypeError, ValueError):
            continue

    return INVALID_DATE_MARKER


def sorted_list_tasks(tasks):
    """Главная функция программы

    Принимает 1 аргумент tasks - список
    Возвращает - отсортированный список задач

    Функция сначала проверяет, что
    передаваемый аргумент является списком.
    Если передается не список, падает исключение TypeError
    Если передается пустой список или список не содержащий задач(dict),
    то возвращается пустой список
    Если задача не содержит ключа name - то мы считаем это невалидной задачей
    и не обрабатываем ее
    Если в задаче есть ключ date, и значение явяляется невалидной датой,
    то функция validate_date() возвращает заглушку "9999-99-99", для того
    чтобы такие задачи сортировались в конец списка full_task или task_not_status

    Когда проверка прошла, с помощью конструкции match/case вызывается функция
    check_key_task(), на проверку содержимого задачи(Ключи, name, status и date).
    Если задача содержит все ключи, то попадает в список full_task,
    Если задача не содержит ключи status и date, то попадает в task_not_status_date
    Если задача не содержит только ключ status, то попадает в task_not_status
    Если задача не содержит ключ date, то попадает в task_not_date
    Затем идет сортировка каждого списка с помощью функции sorted и параметра key.
    Если задача содержит status: "Выполнено", она не обрабатывается и мы ее просто пропускаем
    Если в списке есть задачи в формает dict и также любой другой формат(int, tuple)
    то такие задачи пропускаются и не обрабатываются
    Если в задаче присутствуют ключи name status: '', date: '' -
    то такая задача попадает в full_task и ставится в конец списка после
    сортировки)

    Если задача содержит все ключи или отсутствует только ключ status, то вызывается
    функция validate_date(), на проверку корректности времени. Если время указано не в
    формате YYYY-MM-DD, то с помощью этой функции мы делаем корректный формат даты и
    сортируем по нему.
    Если задача, не содержит status и date - то задача сортируется по Имени
    Если задача не содержит date, то сортируется по status

    В конце идет сложение списков в таком формате:
    Задача со всеми ключами(сортировка по дате) -> Задача не содержащая status(по дате)
    -> Задача без ключа date(сортировка по статусу) -> Задача без status и date(по имени)

    """
    if type(tasks) is not list:
        raise TypeError("Передаваемый объект не является списком")

    full_task = []
    task_not_status_date = []
    task_not_status = []
    task_not_date = []
    for task in tasks:
        match check_key_task(task):
            case "full_task":
                if task.get("status") != "Выполнено":
                    full_task.append(task)
            case "task_not_status_date":
                task_not_status_date.append(task)
            case "task_not_status":
                task_not_status.append(task)
            case "task_not_date":
                if task.get("status") != "Выполнено":
                    task_not_date.append(task)

    sort_list_1 = sorted(full_task, key=validate_date)
    sort_list_2 = sorted(task_not_status_date, key=lambda name: name["name"])
    sort_list_3 = sorted(task_not_status, key=validate_date)
    sort_list_4 = sorted(task_not_date, key=lambda status: status["status"])

    return sort_list_1 + sort_list_3 + sort_list_4 + sort_list_2


if __name__ == "__main__":

    list_tasks = [
        {"name": "Али", "status": "Выполнено", "date": "17.05.2026"},
        {"name": "София", "status": "В работе", "date": "2026-05-11"},
        {"name": "Синергет 5", "status": "В работе", "date": "2026-04-21"},
        {"name": "Карат", "status": "В работе"},
        {"name": "Синергет 4", "status": "В работе"},
        {"name": "Синергет 1"},
        {"name": "Синергет 4", "date": "31.12.2027"},
        {"name": "Синергет 5", "status": "", "date": ""},
    ]

    print(sorted_list_tasks(list_tasks))


#   Тест кейсы:
# check_key_task({"name": "Али", "status": "В работе", "date": "17.05.2026"}) - full_task
# check_key_task({"name": "Али"}) - task_not_status_date
# check_key_task({"name": "Али", "date": "17.05.2026"}) - task_not_status
# check_key_task({"name": "Али", "status": "В работе"}) - task_not_date
# check_key_task({"status": "Закрыта", "date": "17.05.2026"}) - incorrect_task
# check_key_task(5) - incorrect_task


# validate_date({"name": "Али", "status": "В работе", "date": "17.05.2026"}) - 2026-05-17
# validate_date({"name": "Али", "status": "В работе", "date": "2026.05.11"}) - 2026-05-11
# validate_date({"name": "Али", "status": "В работе", "date": ""}) - 9999-99-99
# validate_date({"name": "Али", "status": "В работе", "date": "тест"}) - 9999-99-99


#  sorted_list_tasks([]) - []
#  sorted_list_tasks(5) - TypeError: Передаваемый объект не является списком
#  sorted_list_tasks([5])   - []
#  sorted_list_tasks([{}]) - []
# list_tasks = [
#    {"name": "Али", "status": "Выполнено", "date": "17.05.2026"},
#    {"name": "София", "status": "В работе", "date": "2026-05-11"},
#    {"name": "Синергет 5", "status": "В работе", "date": "2026-04-21"},
#    {"name": "Карат", "status": "В работе"},
#    {"name": "Синергет 4", "status": "В работе"},
#    {"name": "Синергет 1"},
#    {"name": "Синергет 4", "date": "31.12.2027"},
#    {"name": "Синергет 5", "status": "", "date": ""},
# ] - [{'name': 'Синергет 5', 'status': 'В работе', 'date': '2026-04-21'},
#      {'name': 'София', 'status': 'В работе', 'date': '2026-05-11'},
#      {'name': 'Синергет 5', 'status': '', 'date': ''},
#      {'name': 'Синергет 4', 'date': '31.12.2027'},
#      {'name': 'Карат', 'status': 'В работе'},
#      {'name': 'Синергет 4', 'status': 'В работе'},
#      {'name': 'Синергет 1'}]
