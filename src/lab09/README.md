## Лабораторная работа №9
  
**Тема:** «База данных» на CSV. CRUD-операции и CLI.  
  
**Связь с ЛР8:** Используется модель `Student`, валидация (`validate_student`) и форматирование (`format_student`) из 8-й лабораторной работы.  
  
**Файлы:**  
* `src/lab09/group.py` — функции хранилища и CRUD-операции.  
* `src/lab09/cli_students.py` — консольная утилита (argparse).  
  
**Входные данные:** `data/lab09/students.csv` (создается автоматически при первом запуске c первой строчкой `fio,birthdate,group,gpa`).  
  
---  
  
### **Задание А — Функции хранилища и CRUD**  
  
Все функции работают по схеме «загрузить → изменить → сохранить», принимая путь к файлу первым аргументом. В ЛР9 путь к файлу - const (DEFAULT_DB = "data/lab09/students.csv")  
  
**Служебные функции:**    
* `ensure_storage(path)` — создает каталоги и файл с заголовком `fio,birthdate,group,gpa`, если его нет.  
* `load_students(path)` — читает CSV через `DictReader` и прогоняет каждую строку через `student_from_dict` из ЛР8.  
* `save_students(path, students)` — перезаписывает файл целиком через `DictWriter`.  
  
**CRUD-операции:**  
* **Create:** `add_student(path, student)` — валидирует запись (запрещает дубликаты по ФИО) и добавляет в конец.  
* **Read:** `list_students(path, sort_by)` — возвращает список с сортировкой по `fio` или `gpa`. `find_students(path, substr)` — ищет по подстроке в ФИО без учета регистра.  
* **Update:** `update_student(path, fio, **fields)` — обновляет поля первой найденной записи, возвращает `True`/`False`.  
* **Delete:** `remove_student(path, fio)` — удаляет все записи с указанным ФИО, возвращает количество удаленных.  
  
---  
  
### **Задание B — Консольная утилита (CLI)**  
  
**Демонстрация работы (сценарий из 5 команд):**  
  
![Скрины работы программы](/images/lab09/studets_functions_p1.png)  
![Скрины работы программы](/images/lab09/studets_functions_p2.png)  
![Скрины работы программы](/images/lab09/studets_functions_p3.png)  
![Скрины работы программы](/images/lab09/update_remove.png)  
![Задание со звездой](/images/lab09/star_task.png)  
  
```bash
# 1. Добавление
python -m src.lab09.cli_students add --fio "Иванов Иван Иванович" --birthdate "2007-05-14" --group "БИВТ-26-6-1" --gpa 4.3

# 2. Вывод с сортировкой по GPA
python -m src.lab09.cli_students list --sort gpa

# 3. Поиск
python -m src.lab09.cli_students find --q "иВан"

# 4. Обновление
python -m src.lab09.cli_students update --fio "Иванов Иван Иванович" --gpa 4.9

# 5. Удаление
python -m src.lab09.cli_students remove --fio "Петров Петр"

# 6. Статистика (задание с звездой)
python -m src.lab09.cli_students stats