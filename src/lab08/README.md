## Лабораторная работа №8

**Модель данных Student и сериализация в JSON**

---

**Запись `Student`** представляется словарём с фиксированным набором ключей (`STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")`), без использования классов (`class`).

* **Поля записи**:  
  * `fio` (`str`) — ФИО студента, непустая строка после `.strip()`.  
  * `birthdate` (`str`) — дата рождения в формате `YYYY-MM-DD`, проверяется через `date.  fromisoformat(...)` на существование даты и на то, что дата не находится в будущем.  
  * `group` (`str`) — учебная группа (например, `БИВТ-26-6-1`), непустая строка после `.strip()`.  
  * `gpa` (`float`) — средний балл в диапазоне `0 <= gpa <= 5`; допускается `int` (кроме `bool`, так как `isinstance(True, int)` в Python истинно) с приведением к `float`.  
  
* **Функции модуля [models.py](src/lab08/models.py)**:  
  * `make_student(fio, birthdate, group, gpa) -> dict` — собирает словарь по `STUDENT_FIELDS` и валидирует каждое поле (при ошибках выбрасывает `ValueError` с понятным описанием).  
  * `validate_student(rec: dict) -> None` — проверяет готовый словарь: точное совпадение ключей (`set(rec) == set(STUDENT_FIELDS)`), типы и корректность значений всех полей; при нарушении выбрасывает `ValueError`.  
  * `student_age(rec: dict, today=None) -> int` — вычисляет количество полных лет на дату `today` (по умолчанию `date.today()`) с учётом того, наступил ли день рождения в текущем году (`(today.month, today.day) < (b.month, b.day)` уменьшает разницу лет на `1`).  
  * `format_student(rec: dict) -> str` — возвращает строку вида `Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30`.  
  * `student_to_dict(rec: dict) -> dict` — валидирует запись и возвращает новый словарь-копию (чтобы изменение копии не затрагивало исходный объект).  
  * `student_from_dict(d: dict) -> dict` — извлекает поля из `STUDENT_FIELDS`, приводит `gpa` к `float` (если значение числовое и не `bool`) и прогоняет результат через `validate_student`.  

---

### Политика обработки битых записей  
  
**Задание A — Модель Student**  
*Файл*: [models.py](src/lab08/models.py)  
*Ввод*: аргументы функций / словари записей  
*Вывод*: валидные словари `dict`, отформатированные строки `str`, возраст `int` либо исключения `ValueError` / `KeyError`  
  
_**Валидация и работа с записью**_  
![Корректные записи туда-обратно](/images/lab08/roundtrip_ok.png)  
![Запись с неверной датой](/images/lab08/bad_date.png)  
![Запись с gpa = 7](/images/lab08/bad_gpa.png)  
`make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)`  
`student_age(student, today=date(2026, 9, 19))`  
`format_student(student)`  
  
---  
  
**Задание B — Сериализация и десериализация JSON**  
*Файл*: [serialize.py](src/lab08/serialize.py)  
*Ввод*: `data/lab08/students_input.json` / `data/lab08/students_bad.json`  
*Вывод*: `data/lab08/students_output.json`  
  
  
_**Сохранение и загрузка JSON**_  
![Сериализация в JSON](/images/lab08/to_json.png)  
![Десериализация из JSON](/images/lab08/from_json.png)  
`students_to_json(students, "data/lab08/students_output.json")`  
`students_from_json("data/lab08/students_input.json")`  
`students_from_json("data/lab08/students_bad.json")`  
  
---  
  
### Примеры запуска функций  
  
```python
from datetime import date
from src.lab08.models import (
    make_student,
    validate_student,
    student_age,
    format_student,
    student_to_dict,
    student_from_dict,
    update_student,
)
from src.lab08.serialize import students_to_json, students_from_json

s1 = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
validate_student(s1)

print(student_age(s1, today=date(2026, 9, 19)))  # 19
print(format_student(s1))  # Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30

s2 = update_student(s1, gpa=4.8)
print(s1["gpa"])  # 4.3 (исходная запись не изменена)
print(s2["gpa"])  # 4.8

raw = student_to_dict(s2)
restored = student_from_dict(raw)

students_to_json([s1, s2], "data/lab08/students_output.json")
loaded = students_from_json("data/lab08/students_input.json")