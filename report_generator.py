from collections import defaultdict
from tabulate import tabulate

def generate_student_performance_report(data):
    student_grades = defaultdict(list)
    for record in data:
        grade = float(record['grade'])
        student_grades[record['student_name']].append(grade)

    report_data = []
    for student, grades in student_grades.items():
        average = sum(grades) / len(grades)
        report_data.append([student, round(average, 1)])
    report_data.sort(key=lambda x: x[1], reverse=True)

    numbered_data = []
    for i, (student, grade) in enumerate(report_data, 1):
        numbered_data.append([i, student, grade])

    print(tabulate(numbered_data, headers=["", "student_name", "grade"], tablefmt="grid"))

def generate_empty_report(data):
    """
    Пустой отчет для демонстрации расширяемости.
    Выводит сообщение о том, что отчет пуст.
    """
    print("Это пустой отчет. Функциональность еще не реализована.")
    print(f"Обработано {len(data)} записей.")