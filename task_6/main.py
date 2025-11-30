with open(r"D:\Python\ipo_lr_5\task_6\text.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()


with open(r"D:\Python\ipo_lr_5\task_6\output.txt", "w", encoding="utf-8") as file:
    for i, line in enumerate(lines, 1):
        file.write(f"{i}: {line}")