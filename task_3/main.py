# Открываем файл в режиме чтения с указанием кодировки
with open(r"D:\Python\ipo_lr_5\task_3\text.txt", "r", encoding="utf-8") as file:
    text = file.read()  # читаем весь текст

# Разбиваем текст на слова по пробелам и считаем их количество
words = text.split()
print(f"Количество слов в файле: {len(words)}")
