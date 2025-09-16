import pytest
from data_processor import load_data
import tempfile
import os


def test_load_data():
    # Создаем временный CSV файл для теста
    csv_content = """student_name,subject,teacher_name,date,grade
Иванов Иван,Математика,Петров Петр,2023-10-10,5
Сидоров Сидор,Физика,Иванов Иван,2023-10-11,4"""

    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, encoding='utf-8') as f:
        f.write(csv_content)
        temp_file = f.name

    try:
        result = load_data([temp_file])
        assert len(result) == 2
        assert result[0]['student_name'] == 'Иванов Иван'
        assert result[0]['grade'] == 5.0
        assert result[1]['student_name'] == 'Сидоров Сидор'
        assert result[1]['grade'] == 4.0
    finally:
        os.unlink(temp_file)