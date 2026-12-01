from python_labs.src.lab08.models import *
import json
from pathlib import Path
# imports

def students_to_json(students, path: str | Path) -> None:
    """
    Сохраняет список студентов в JSON-файл.
    Каждый студент сериализуется через student_to_dict.
    Кодировка UTF-8, ensure_ascii=False, indent=2.
    """
    p = Path(path)
    data = []
    for s in students:
        data.append(student_to_dict(s))

    with p.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def students_from_json(path: str | Path):
    p = Path(path)
    with p.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("JSON must contain a list of students")

    result = []
    for d in data:
        result.append(student_from_dict(d))
    return result