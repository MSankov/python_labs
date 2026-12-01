# imports
from datetime import *


STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    # TODO: добавить нормальную валидацию формата даты и диапазона gpa
    try:
        datetime.strptime(birthdate, "%Y/%m/%d")

    except ValueError as e:
        # (по-хорошему, тут должен быть raise ValueError(...))
        raise ValueError("warning: birthdate format might be invalid") from e
    
        #raise ValueError("warning: birthdate format might be invalid")
        #print("warning: birthdate format might be invalid")

    dt = datetime.strptime(birthdate, "%Y/%m/%d")
    if dt > datetime.now():
        raise ValueError("birthdate cannot be in the future")
    
    if not (0 <= gpa <= 10):
        raise ValueError("gpa must be between 0 and 10")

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

    validate_student(d)
    return student_to_dict(d)

def format_student(rec):
    # TODO: f"{}, {}, {}"
    #return rec["fio"], rec["group"], rec["gpa"]
    return f"{rec['fio']}, {rec['birthdate']}, {rec['group']}, {rec['gpa']}"