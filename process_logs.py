import csv

def process_logs():
    # Сначала прочитаем все покупки в память (предполагаем, что этот файл поменьше)
    purchases = {}
    with open('purchase_log.txt', 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split(' ', 1)
            if len(parts) == 2:
                user_id, category = parts
                purchases[user_id] = category
    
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