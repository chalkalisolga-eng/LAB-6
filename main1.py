# Створення словника, де ключ - це жанр, а значення - назва гри
games_dict = {
    "simulations": "Euro Track Simulator",
    "adventure": "Myst",
    "rts": "Kingdom Two Crowns",
    "action": "Grand Theft Auto",
    "sports": "FIFA"
}

# Виведення вмісту словника у форматі "ключ: значення"
# Метод .items() дозволяє отримати і ключ, і значення одночасно в циклі
for genre, game in games_dict.items():
    print(f"{genre}: {game}")