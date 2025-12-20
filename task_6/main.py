# Мозалевский Глеб
# Открываю исходный файл text.txt в режиме чтения, указываю кодировку UTF-8 для корректной работы с русским текстом
with open(r"D:\Python\ipo_lr_5\task_6\text.txt", "r", encoding="utf-8") as file:
    # Считываю все строки файла в список
    lines = file.readlines()

# Открываю новый файл output.txt в режиме записи, чтобы сохранить результат
with open(r"D:\Python\ipo_lr_5\task_6\output.txt", "w", encoding="utf-8") as file:
    # Перебираю все строки вместе с их индексами, начиная с 1
    for i, line in enumerate(lines, 1):
        # Записываю номер строки и сам текст в новый файл
        file.write(f"{i}: {line}")
