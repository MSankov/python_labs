import csv
from pathlib import Path
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open("w", newline="", encoding="utf-8") as f: # TODO: здесь должен появиться заголовок
            writer = csv.writer(f)
            writer.writerow(STUDENT_FIELDS)



def load_students(path) -> list[dict]:
    # TODO: реализовать чтение строк из csv через DictReader + student_from_dict
    ensure_storage(path) #проверка на то, что файл вообще есть, и если его нет, создаем
    path = Path(path)
    rows = []
    
    with path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        
        # 1. Проверка заголовка
        if reader.fieldnames != list(STUDENT_FIELDS):
            raise ValueError(f"Неверный заголовок CSV. Ожидается: {STUDENT_FIELDS}")
            
        # 2. Чтение строк
        for row in reader:
            rows.append(student_from_dict(row))
            
    return rows


def save_students(path, students):
    # TODO: реализовать запись через DictWriter (newline="", encoding="utf-8")
    path = Path(path)
    
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)
    

def list_students(path, sort_by=None) -> list[dict]:
    #Возвращает всех студентов. Сортирует по fio или gpa, если указано.
    # TODO: реализовать сортировку по sort_by
    students = load_students(path)
    
    if sort_by is None:
        return students
        
    elif sort_by == "fio":
        # Сортируем по алфавиту (по строке)
        return sorted(students, key=lambda x: x["fio"])
        
    elif sort_by == "gpa":
        # Сортируем по числу (по убыванию: от лучших к худшим)
        # Если хочешь по возрастанию, убери reverse=True
        return sorted(students, key=lambda x: x["gpa"], reverse=True)
        
    else:
        # Если передали что-то другое (например, "age")
        raise ValueError(f"Неизвестное {sort_by}. Допустимо: None, 'fio', 'gpa'")

    
def add_student(path, student: dict):
    # TODO: validate_student, затем load → append → save
    validate_student(student)
    
    students = load_students(path)
    
    #Проверка на дубликат по ФИО
    for s in students:
        if s["fio"] == student["fio"]:
            raise ValueError(f"Студент с ФИО '{student['fio']}' уже существует в базе!")
            
    students.append(student)
    save_students(path, students)


def find_students(path, substr):
    rows = load_students(path)
    substr = substr.lower()
    result = []
    
    for r in rows:
        # Разбиваем ФИО на слова: ["Иванов", "Иван", "Иванович"]
        words = r["fio"].lower().split()
        
        # Проверяем, есть ли искомое слово среди этих слов
        if substr in words: 
            result.append(r)
            
    return result

def find_students(path, substr):
    rows = load_students(path)
    # TODO: без учёта регистра
    return [r for r in rows if substr.lower() in r["fio"].lower()]


def remove_student(path, fio: str) -> int:
    rows = load_students(path)
    # TODO: удалить ВСЕ вхождения и вернуть их количество
    removed_count = 0
    
    # Идем по списку С КОНЦА В НАЧАЛО (reverse=True)
    # Это спасает от сдвига индексов при удалении!
    for i, r in reversed(list(enumerate(rows))):
        if r["fio"] == fio:
            rows.pop(i)
            removed_count += 1
            
    if removed_count > 0:
        save_students(path, rows)
        
    return removed_count


def update_student(path, fio, **fields) -> bool:
    """Обновляет поля первой записи с указанным ФИО."""
    # TODO: реализовать обновление с валидацией результата
    students = load_students(path)
    
    for s in students:
        if s["fio"] == fio:
            # 1. Проверяем, что не пытаемся изменить несуществующее поле
            for key in fields:
                if key not in STUDENT_FIELDS:
                    raise KeyError(f"Неизвестное поле: {key}")
                
                # Меняем значение
                s[key] = fields[key]
            
            # 2. ВАЖНО: валидируем измененную запись
            # Если пользователь ввел gpa=10, validate_student выбросит ValueError
            validate_student(s)
            
            # 3. Сохраняем файл
            save_students(path, students)
            return True

def stats(path) -> dict:
    """Собирает статистику по студентам."""
    students = load_students(path)
    
    if not students:
        return {
            "count": 0, 
            "min_gpa": 0, 
            "max_gpa": 0, 
            "avg_gpa": 0, 
            "groups": {}, 
            "top_5_students": []
        }

    
    gpas = [s["gpa"] for s in students]
    

    groups = {}
    for s in students:
        groups[s["group"]] = groups.get(s["group"], 0) + 1
        
    top_5 = sorted(students, key=lambda x: x["gpa"], reverse=True)[:5]
    
    top_5_formatted = [{"fio": s["fio"], "gpa": s["gpa"]} for s in top_5]

    return {
        "count": len(students),
        "min_gpa": min(gpas),
        "max_gpa": max(gpas),
        "avg_gpa": round(sum(gpas) / len(gpas), 2), # округляем до 2 знаков
        "groups": groups,
        "top_5_students": top_5_formatted
    }