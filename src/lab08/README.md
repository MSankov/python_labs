## Лабораторная работа №8

**Модель данных Student и сериализация в JSON**

---

**Запись `Student`** представляется словарём с фиксированным набором ключей (`STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")`)
  
* **Поля записи**:  
  * `fio` (`str`) — ФИО студента, непустая строка после `.strip()`.  
  * `birthdate` (`str`) — дата рождения в формате `YYYY-MM-DD`, проверяется через `date.  fromisoformat(...)` на существование даты и на то, что дата не находится в будущем.  
  * `group` (`str`) — учебная группа (например, `БИВТ-26-6-4`), непустая строка после `.strip()`.  
  * `gpa` (`float`) — средний балл в диапазоне `0 <= gpa <= 5`; допускается `int`.  
  
* **Функции модуля [models.py](models.py)**:  
  * `make_student(fio, birthdate, group, gpa) -> dict` — собирает словарь по `STUDENT_FIELDS` и валидирует каждое поле (при ошибках выбрасывает `ValueError` с понятным описанием).  
  * `validate_student(rec: dict) -> None` — проверяет готовый словарь: точное совпадение ключей, типы и корректность значений всех полей; при нарушении выбрасывает `ValueError`.  
  * `student_age(rec: dict, today=None) -> int` — вычисляет количество полных лет на дату `today` (по умолчанию `date.today()`) с учётом того, наступил ли день рождения в текущем году уменьшает разницу лет на 1.  
  * `format_student(rec: dict) -> str` — возвращает строку вида `Иванов И.И. (БИВТ-26-6-1), 19 лет, GPA 4.30`.  
  * `student_to_dict(rec: dict) -> dict` — валидирует запись и возвращает новый словарь-копию (чтобы изменение копии не затрагивало исходный объект).  
  * `student_from_dict(d: dict) -> dict` — извлекает поля из `STUDENT_FIELDS`, приводит `gpa` к `float` и прогоняет результат через `validate_student`.  

---

### Политика обработки битых записей  
  
**Задание A — Модель Student**  
*Файл*: [models.py](models.py)  
*Ввод*: аргументы функций / словари записей  
*Вывод*: валидные словари `dict`, отформатированные строки `str`, возраст `int` либо исключения `ValueError` / `KeyError`  
  
_**Валидация и работа с записью**_  
![Корректные записи](/images/lab08/correct_make_student.png)  
![Запись с неверной датой и не верным gpa](/images/lab08/uncorrect_gpa_and_time.png)    
`make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)`  
`student_age(student, today=date(2026, 9, 19))`  
`format_student(student)`  
  
---  
  
**Задание B — Сериализация и десериализация JSON**  
*Файл*: [serialize.py](serialize.py)  
*Ввод*: `data/lab08/students_input.json` / `data/lab08/students_bad.json`  
*Вывод*: `data/lab08/students_output.json`  
  
  
_**Сохранение и загрузка JSON**_  
![Сериализация в JSON](/images/lab08/record2json.png)  
`students = [{"fio": "Иванов Иван", "birthdate": "2007-05-14", "group": "БИВТ-26-6-1", "gpa": 4.3},{"fio": "Петров Петр", "birthdate": "2006-11-20", "group": "БИВТ-26-6-2", "gpa": 4.8}]`  
`students_to_json(students, "data/lab08/students_output.json")`  
  
![Десериализация из JSON](/images/lab08/student_fron_json_goodinput.png)  
`print(students_from_json('data/lab08/students_input.json'))`  
   
![Плохой JSON](/images/lab08/bad_input.png)  
`students_from_json('data/lab08/students_bad.json')`  
  
---  
  
### Примеры запуска функций  
  
```python
from datetime import date
from src.lab08.models import *
from src.lab08.serialize import *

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
