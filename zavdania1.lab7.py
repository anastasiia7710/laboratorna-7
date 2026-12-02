temperature = {
    "Понеділок": 12,
    "Вівторок": 15,
    "Середа": 9
}
print("Початковий словник:")
print(temperature)
day = "Вівторок"
print(f"\nТемпература у {day.lower()}: {temperature.get(day)} °C")
temperature["Четвер"] = 18
print("\nПісля додавання четверга:")
print(temperature)
temperature["Середа"] = 11
print("\nПісля зміни температури в середу:")
print(temperature)
del temperature["Понеділок"]
print("\nПісля видалення понеділка:")
print(temperature)
print("\nОновлений словник:")
print(temperature)
