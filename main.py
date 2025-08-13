import os

if os.path.exists('file.txt'):
    with open('file.txt', 'r', encoding='utf-8') as file:
        error_lines=0
        for line in file:
            if 'error' in line.lower():
                error_lines+=1
        print(f"Строк с error: {error_lines}")

else:
    print('Файл не найден')
