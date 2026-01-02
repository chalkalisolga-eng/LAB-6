# 1. Початковий словник з усіма акціями
stocks = {
    'FB': 10.75,
    'HPQ': 37.2,
    'ACME': 45.23,
    'IBM': 205.55,
    'AAPL': 612.78
}

# 2. Список ідентифікаторів, які ми вважаємо "технологічними компаніями"
# (на основі того, що показано у вихідних даних завдання)
tech_keys = ['AAPL', 'IBM', 'HPQ']

# 3. Програмно створюємо новий словник, відбираючи тільки потрібні компанії
# Ми використовуємо генератор словників (dictionary comprehension)
stocks = {ticker: price for ticker, price in stocks.items() if ticker in tech_keys}

# 4. Сортуємо для виводу.
# На скриншоті видно порядок: 612.78 -> 205.55 -> 37.2 (спадання ціни)
# items() повертає пари (ключ, значення). Ми сортуємо за значенням (x[1]), reverse=True означає спадання.
sorted_tech_stocks = sorted(stocks.items(), key=lambda x: x[1], reverse=True)

# 5. Виводимо результат
print("Вихідні дані:\n")
for ticker, price in sorted_tech_stocks:
    print(f"{ticker} {price}")