import os
from datetime import datetime
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from core.models import Subject, Teacher, Class, Student, Schedule, Grade


def find_teacher(raw_name):
    parts = raw_name.strip().split()
    if len(parts) == 2:
        first, second = parts
        teacher = Teacher.objects.filter(
            first_name__iexact=first, last_name__iexact=second
        ).first()
        if teacher:
            return teacher
        return Teacher.objects.filter(
            last_name__iexact=first, first_name__iexact=second
        ).first()
    return Teacher.objects.filter(last_name__iexact=raw_name.strip()).first()


def find_student(raw_name):
    parts = raw_name.strip().split()
    if len(parts) == 2:
        first, second = parts
        student = Student.objects.filter(
            first_name__iexact=first, last_name__iexact=second
        ).first()
        if student:
            return student
        return Student.objects.filter(
            last_name__iexact=first, first_name__iexact=second
        ).first()
    return Student.objects.filter(last_name__iexact=raw_name.strip()).first()


def add_subject():
    name = input("Назва предмета: ").strip()
    description = input("Опис предмета: ").strip()

    if not name:
        print("Помилка: назва предмета не може бути порожньою.")
        return

    if Subject.objects.filter(name__iexact=name).exists():
        print(f"Помилка: предмет '{name}' уже існує.")
        return

    subject = Subject.objects.create(name=name, description=description)
    print(f"Додано предмет: {subject}")


def add_teacher():
    first_name = input("Ім'я вчителя: ").strip()
    last_name = input("Прізвище вчителя: ").strip()
    subject_name = input("Назва предмета: ").strip()

    if not first_name or not last_name:
        print("Помилка: ім'я та прізвище обов'язкові.")
        return

    subject = Subject.objects.filter(name__iexact=subject_name).first()
    if not subject:
        print(f"Помилка: предмет '{subject_name}' не знайдено в базі.")
        return

    teacher = Teacher.objects.create(
        first_name=first_name,
        last_name=last_name,
        subject=subject,
    )
    print(f"Додано вчителя: {teacher}")


def add_class():
    name = input("Назва класу (наприклад, 7-А): ").strip()
    year_raw = input("Рік навчання (ціле число): ").strip()

    if not name:
        print("Помилка: назва класу не може бути порожньою.")
        return

    if not year_raw.isdigit() or int(year_raw) <= 0:
        print("Помилка: рік навчання має бути додатним цілим числом.")
        return

    if Class.objects.filter(name__iexact=name).exists():
        print(f"Помилка: клас '{name}' уже існує.")
        return

    school_class = Class.objects.create(name=name, year=int(year_raw))
    print(f"Додано клас: {school_class}")


def add_student():
    first_name = input("Ім'я учня: ").strip()
    last_name = input("Прізвище учня: ").strip()
    class_name = input("Назва класу: ").strip()

    if not first_name or not last_name:
        print("Помилка: ім'я та прізвище обов'язкові.")
        return

    school_class = Class.objects.filter(name__iexact=class_name).first()
    if not school_class:
        print(f"Помилка: клас '{class_name}' не знайдено в базі.")
        return

    student = Student.objects.create(
        first_name=first_name,
        last_name=last_name,
        school_class=school_class,
    )
    print(f"Додано учня: {student}")


def add_schedule():
    day_of_week = input("День тижня: ").strip()
    start_time_raw = input("Година початку (ГГ:ХХ, наприклад 08:30): ").strip()
    subject_name = input("Назва предмета: ").strip()
    class_name = input("Назва класу: ").strip()
    teacher_raw = input("Вчитель (Ім'я Прізвище або Прізвище): ").strip()

    if not day_of_week:
        print("Помилка: день тижня не може бути порожнім.")
        return

    try:
        start_time = datetime.strptime(start_time_raw, "%H:%M").time()
    except ValueError:
        print("Помилка: введіть час у форматі ГГ:ХХ (наприклад, 09:15).")
        return

    subject = Subject.objects.filter(name__iexact=subject_name).first()
    if not subject:
        print(f"Помилка: предмет '{subject_name}' не знайдено.")
        return

    school_class = Class.objects.filter(name__iexact=class_name).first()
    if not school_class:
        print(f"Помилка: клас '{class_name}' не знайдено.")
        return

    teacher = find_teacher(teacher_raw)
    if not teacher:
        print(f"Помилка: вчителя '{teacher_raw}' не знайдено.")
        return

    item = Schedule.objects.create(
        day_of_week=day_of_week,
        start_time=start_time,
        subject=subject,
        school_class=school_class,
        teacher=teacher,
    )
    print(f"Додано заняття в розклад: {item}")


def add_grade():
    student_raw = input("Учень (Ім'я Прізвище або Прізвище): ").strip()
    subject_name = input("Назва предмета: ").strip()
    value_raw = input("Оцінка (1-12): ").strip()
    date_raw = input("Дата (РРРР-ММ-ДД, наприклад 2026-12-20): ").strip()

    student = find_student(student_raw)
    if not student:
        print(f"Помилка: учня '{student_raw}' не знайдено.")
        return

    subject = Subject.objects.filter(name__iexact=subject_name).first()
    if not subject:
        print(f"Помилка: предмет '{subject_name}' не знайдено.")
        return

    if not value_raw.isdigit() or not (1 <= int(value_raw) <= 12):
        print("Помилка: оцінка має бути цілим числом від 1 до 12.")
        return

    try:
        grade_date = datetime.strptime(date_raw, "%Y-%m-%d").date()
    except ValueError:
        print("Помилка: введіть дату у форматі РРРР-ММ-ДД.")
        return

    grade = Grade.objects.create(
        student=student,
        subject=subject,
        value=int(value_raw),
        date=grade_date,
    )
    print(f"Додано оцінку: {grade}")


def main():
    actions = {
        "1": ("Додати предмет", add_subject),
        "2": ("Додати вчителя", add_teacher),
        "3": ("Додати клас", add_class),
        "4": ("Додати учня", add_student),
        "5": ("Додати заняття в розклад", add_schedule),
        "6": ("Додати оцінку", add_grade),
    }

    while True:
        print("\n=== Система керування шкільним розкладом ===")
        for key, (title, _) in actions.items():
            print(f"{key}. {title}")
        print("0. Вихід")

        choice = input("Оберіть дію: ").strip()
        if choice == "0":
            print("Роботу завершено.")
            break

        action = actions.get(choice)
        if not action:
            print("Невірний пункт меню. Спробуйте ще раз.")
            continue

        action[1]()


if __name__ == "__main__":
    main()
