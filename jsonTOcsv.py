import json
import csv

with open('Прил_1\Заказчики.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

headers = list(data[0].keys())

with open('output.csv', 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=headers)

    writer.writeheader()

    for item in data:
        writer.writerow(item)