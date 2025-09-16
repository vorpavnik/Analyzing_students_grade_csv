import csv


def load_data(file_paths):
    all_records = []

    for file_path in file_paths:
        with open(file_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                row['grade'] = float(row['grade'])
                all_records.append(row)

    return all_records