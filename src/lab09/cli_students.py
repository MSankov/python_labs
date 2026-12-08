import argparse
import sys
import json
from src.lab09.group import *
from src.lab08.models import *

DEFAULT_DB = "data/lab09/students.csv"

def main():
    # 1. Создаем главный парсер
    parser = argparse.ArgumentParser(description="База данных студентов (CRUD)")
    
    # Общий параметр для всех команд (путь к файлу)
    parser.add_argument("--db", default=DEFAULT_DB, help="Путь к CSV файлу")
    
    # 2. Создаем подкоманды
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # --- Команда add ---
    add_parser = subparsers.add_parser("add", help="Добавить студента")
    add_parser.add_argument("--fio", required=True, help="ФИО студента")
    add_parser.add_argument("--birthdate", required=True, help="Дата рождения (YYYY-MM-DD)")
    add_parser.add_argument("--group", required=True, help="Номер группы")
    add_parser.add_argument("--gpa", required=True, type=float, help="Средний балл")
    
    # --- Команда list ---
    list_parser = subparsers.add_parser("list", help="Показать всех студентов")
    list_parser.add_argument("--sort", choices=["fio", "gpa"], default=None, help="Сортировка")
    
    # --- Команда find ---
    find_parser = subparsers.add_parser("find", help="Поиск по ФИО")
    find_parser.add_argument("--q", required=True, help="Подстрока для поиска")
    
    # --- Команда remove ---
    rem_parser = subparsers.add_parser("remove", help="Удалить по ФИО")
    rem_parser.add_argument("--fio", required=True, help="ФИО для удаления")
    
    # --- Команда update ---
    upd_parser = subparsers.add_parser("update", help="Обновить данные студента")
    upd_parser.add_argument("--fio", required=True, help="ФИО студента для поиска")
    upd_parser.add_argument("--birthdate", help="Новая дата рождения")
    upd_parser.add_argument("--group", help="Новая группа")
    upd_parser.add_argument("--gpa", type=float, help="Новый средний балл")
    
    # --- Команда stats (Звездочка) ---
    subparsers.add_parser("stats", help="Показать статистику")
    
    # 3. Читаем аргументы, которые ввел пользователь
    args = parser.parse_args()
    
    # Создаем файл и папки, если их нет, перед любой командой
    ensure_storage(args.db)
    
    # 4. Обрабатываем команды
    try:
        if args.command == "add":
            # Используем make_student из 8-й лабы для валидации!
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print(f"Студент {args.fio} успешно добавлен.")
            
        elif args.command == "list":
            students = list_students(args.db, args.sort)
            if not students:
                print("База данных пуста.")
            for s in students:
                print(format_student(s))  # Красивый вывод из 8-й лабы
                
        elif args.command == "find":
            found = find_students(args.db, args.q)
            if not found:
                print(f"Студенты по запросу '{args.q}' не найдены.")
            for s in found:
                print(format_student(s))
                
        elif args.command == "remove":
            count = remove_student(args.db, args.fio)
            print(f"Удалено записей: {count}")
            
        elif args.command == "update":
            # Собираем только те поля, которые передали в CLI
            fields = {}
            if args.birthdate: fields["birthdate"] = args.birthdate
            if args.group: fields["group"] = args.group
            if args.gpa is not None: fields["gpa"] = args.gpa
            
            success = update_student(args.db, args.fio, **fields)
            if success:
                print(f"Данные студента {args.fio} обновлены.")
            else:
                print(f"Студент {args.fio} не найден.", file=sys.stderr)
                sys.exit(1)
                
        elif args.command == "stats":
            # Звездочка: выводим красивый JSON
            result = stats(args.db)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            
    except ValueError as e:
        # Ловим ошибки валидации (например, gpa > 5)
        print(f"Ошибка валидации: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyError as e:
        # Ловим ошибки неизвестных полей
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        # Ловим всё остальное
        print(f"Неизвестная ошибка: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()