import argparse
import sys
from data_processor import load_data
from report_generator import generate_student_performance_report, generate_empty_report


def main():
    parser = argparse.ArgumentParser(description='Анализ успеваемости студентов')
    parser.add_argument('--files', nargs='+', required=True, help='Пути к CSV файлам')
    parser.add_argument('--report', required=True, help='Название отчета')

    args = parser.parse_args()

    if args.report == 'student-performance':
        try:
            data = load_data(args.files)
        except Exception as e:
            print(f"Ошибка при чтении файлов: {e}")
            sys.exit(1)
        generate_student_performance_report(data)

    # Добавление логики формирования других отчетов через elif, пример:
    elif args.report == 'report-empty':
        data = load_data(args.files)
        generate_empty_report(data)

    else:
        print(f"Неизвестный отчет: {args.report}")
        sys.exit(1)


if __name__ == '__main__':
    main()