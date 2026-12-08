# imports
from datetime import *


STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    # TODO: добавить нормальную валидацию формата даты и диапазона gpa
    try:
        dt = date.fromisoformat(birthdate)
        #datetime.strptime(birthdate, "%Y/%m/%d")

    except ValueError as e:
        # (по-хорошему, тут должен быть raise ValueError(...))
        raise ValueError("birthdate format might be invalid") from e
    
        #raise ValueError("warning: birthdate format might be invalid")
        #print("warning: birthdate format might be invalid")

    #dt = datetime.strptime(birthdate, "%Y/%m/%d")
    dt = date.fromisoformat(birthdate)
    if dt > date.today():
        raise ValueError("birthdate cannot be in the future")
    
    if not (0 <= gpa <= 5):
        raise ValueError("gpa must be between 0 and 5")

    return {"fio": fio, "birthdate": birthdate, "group": group, "gpa": gpa}


def validate_student(rec):
    # TODO: проверить набор ключей и каждое значение
    if "fio" not in rec:
        raise ValueError("no fio")
    if 'birthdate' not in rec:
        raise ValueError("no birthdate")
    if 'group' not in rec:
        raise ValueError("no group")
    if 'gpa' not in rec:
        raise ValueError('no gpa')

    expected = {"fio", "birthdate", "group", "gpa"}
    extra = set(rec) - expected
    if extra:
        raise ValueError(f"unexpected keys: {extra}")


    try:
        dt = date.fromisoformat(rec["birthdate"])
    except ValueError as e:
        raise ValueError("birthdate format is invalid or date doesn't exist") from e
        
    if dt > date.today():
        raise ValueError("birthdate cannot be in the future")

    
    if not isinstance(rec["gpa"], (int, float)) or isinstance(rec["gpa"], bool):
        raise ValueError("gpa must be a number")
    if not (0 <= rec["gpa"] <= 5):
        raise ValueError("gpa must be between 0 and 5")
    
    #все пропущенные ключи
    #missing = {"fio", "birthdate", "group", "gpa"} - set(rec)  
    #if missing:
    #    raise ValueError(f"missing keys: {missing}")

def student_age(rec, today=None):
    b = date.fromisoformat(rec["birthdate"])
    today = today or date.today()
    age = today.year - b.year
    if (today.month, today.day) < (b.month, b.day):
        age = age - 1
    return age


def student_to_dict(rec):
    # TODO: проверить полноценность полей; вернуть копию, а не rec
    return {
    "fio": rec["fio"],
    "birthdate": rec["birthdate"],
    "group": rec["group"],
    "gpa": rec["gpa"],
    }


def student_from_dict(d):
    # TODO: реализовать десериализацию из словаря с валидацией
    if not isinstance(d, dict):
        raise ValueError("record must be a dict")

    required = {"fio", "birthdate", "group", "gpa"}
    missing = required - set(d)
    if missing:
        raise ValueError(f"missing keys: {missing}")

    new_d = d.copy()
    
    try:
        new_d["gpa"] = float(new_d["gpa"])
    except (ValueError, TypeError):
        raise ValueError("gpa must be a number")

    validate_student(new_d)
    
    return student_to_dict(new_d)


def format_student(rec):
    # TODO: f"{}, {}, {}"
    #return rec["fio"], rec["group"], rec["gpa"]
    return f"{rec['fio']}, {rec['birthdate']}, {rec['group']}, {rec['gpa']}"


'''
###Корректные записи

#Создаем запись
s1 = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
print("Исходная запись:", s1)

#Считаем возраст (на 19 сентября 2026 года ему еще нет 19)
age = student_age(s1, today=date(2026,9,19))
print("Возраст:", age)

#Форматируем
print("Красивый вывод:", format_student(s1))

#Сериализуем и десериализуем обратно
d = student_to_dict(s1)
restored = student_from_dict(d)
print("Восстановленная запись:", restored)
print("Совпадает с исходной?", s1 == restored)'''

'''
###Запись с неверной датой

try:
    make_student("Петров Петр", "2003-02-30", "БИВТ-26-6-2", 4.5)
except ValueError as e:
    print(f"{e}")

###Запись GPA > 5

try:
    make_student("Сидоров Сидор", "2006-11-20", "БИВТ-26-6-3", 7.0)
except ValueError as e:
    print(f"{e}")
'''
