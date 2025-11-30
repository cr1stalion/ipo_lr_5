text = str(input("Введите строку "))
char_list = list(text)
k = 1
for i in range (len(char_list)):
    if char_list[i] == "е":
        print(f"{k}-ый индекс с буквой е: {i}")
        k+=1