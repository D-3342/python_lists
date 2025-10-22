words = ["Москва", "Санкт-Петербург", "Казань", "Екатеринбург"]
word_to_find = input("Введите город: ")

if word_to_find in words:
    print(True)
else:
    print(False)