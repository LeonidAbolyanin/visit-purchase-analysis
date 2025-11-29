import csv
import json

def process_logs():
    # Сначала прочитаем все покупки в память (предполагаем, что этот файл поменьше)
    purchases = {}
    with open('purchase_log.txt', 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:  # Пропускаем пустые строки
                try:
                    data = json.loads(line)
                    if 'user_id' in data and 'category' in data:
                        purchases[data['user_id']] = data['category']
                except json.JSONDecodeError:
                    # Пропускаем строки, которые не являются валидным JSON
                    continue

    # Обрабатываем visit_log.csv построчно
    with open('visit_log.csv', 'r', encoding='utf-8') as infile, \
            open('funnel.csv', 'w', encoding='utf-8', newline='') as outfile:

        reader = csv.reader(infile)
        writer = csv.writer(outfile)

        # Записываем заголовок
        writer.writerow(['user_id', 'source', 'category'])

        # Пропускаем заголовок во входном файле
        next(reader)

        # Обрабатываем каждую строку
        for row in reader:
            if len(row) >= 2:
                user_id, source = row[:2]
                # Проверяем, была ли покупка у этого пользователя
                if user_id in purchases:
                    category = purchases[user_id]
                    writer.writerow([user_id, source, category])

if __name__ == "__main__":
    process_logs()
    print("Файл funnel.csv успешно создан!")
