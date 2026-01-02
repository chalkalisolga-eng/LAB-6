# 1. Зчитуємо два рядки слів з клавіатури
line1 = input("Введіть перший рядок слів: ")
line2 = input("Введіть другий рядок слів: ")

# 2. Розбиваємо рядки на слова (split) і одразу перетворюємо їх у множини (set)
set1 = set(line1.split())
set2 = set(line2.split())

# 3. Знаходимо спільні елементи (перетин множин &)
common_elements = set1 & set2

# 4. Сортуємо результат (щоб отримати White Green, а не навпаки, сортуємо у зворотному порядку)
result = sorted(list(common_elements), reverse=True)

# 5. Виводимо результат
print("\nВихідні дані:")
print(*result)