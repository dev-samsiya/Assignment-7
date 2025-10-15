"""
csv_create_load.py
Creates a CSV file and demonstrates loading it into a list of dictionaries.
Each row becomes a dict mapping column name -> value (strings by default).
"""

import csv
from typing import List, Dict

def create_sample_csv(path: str):
    """
    Create a small CSV file with headers.
    """
    rows = [
        {'id': '1', 'name': 'Alice',  'age': '28', 'city': 'Chennai'},
        {'id': '2', 'name': 'Bob',    'age': '32', 'city': 'Mumbai'},
        {'id': '3', 'name': 'Clara',  'age': '25', 'city': 'Bengaluru'},
    ]
    fieldnames = ['id', 'name', 'age', 'city']
    with open(path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            writer.writerow(r)

def load_csv_to_list_of_dicts(path: str) -> List[Dict[str, str]]:
    """
    Loads CSV rows into a list of dictionaries.
    Each value is kept as string; you can convert types as needed later.
    """
    with open(path, 'r', newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        return [row for row in reader]

# Example usage
if __name__ == '__main__':
    csv_path = 'people.csv'
    print('Creating sample CSV...')
    create_sample_csv(csv_path)

    print('Loading CSV into data structure...')
    data = load_csv_to_list_of_dicts(csv_path)
    print('Loaded rows:')
    for row in data:
        print(row)
