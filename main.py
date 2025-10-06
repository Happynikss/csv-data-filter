import pandas as pd

# Завантажуємо CSV з обробкою помилки
try:
    data = pd.read_csv("data.csv")
except FileNotFoundError:
    print("File data.csv not found!")
    exit()

# Фільтруємо користувачів старших за 25 років
filtered = data[data["Age"] > 25]

# Сортуємо їх за віком
sorted_data = filtered.sort_values(by="Age")

sorted_data.to_csv("results.csv", index=False)

print("Data filtered and saved to results.csv")