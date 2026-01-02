# Зчитуємо рядок з клавіатури
text = input("Введіть рядок символів: ")

# Створюємо порожній словник
char_counts = {}

# Проходимо по кожному символу у введеному рядку
for char in text:
    if char in char_counts:
        char_counts[char] += 1
    else:
        char_counts[char] = 1

# Виводимо результат (словник)
print(char_counts)