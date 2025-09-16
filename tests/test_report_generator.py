from report_generator import generate_student_performance_report


def test_generate_student_performance_report(capsys):
    test_data = [
        {'student_name': 'Иванов Иван', 'grade': 5.0},
        {'student_name': 'Иванов Иван', 'grade': 3.0},
        {'student_name': 'Петров Петр', 'grade': 4.0}
    ]

    generate_student_performance_report(test_data)
    captured = capsys.readouterr()
    assert 'Иванов Иван' in captured.out
    assert 'Петров Петр' in captured.out
    assert '4.0' in captured.out or '4' in captured.out