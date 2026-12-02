temperature = {
    "Понеділок": 12,
    "Вівторок": 15,
    "Середа": 9,
    "Четвер": 18,
    "П'ятниця": 14
}
print("Температура за днями:")
for day, temp in temperature.items():
    print(f"{day}: {temp} °C")
average = sum(temperature.values()) / len(temperature)
print(f"\nСередня температура: {average:.1f} °C")
hottest_day = max(temperature, key=temperature.get)
print(f"Найтепліший день: {hottest_day} ({temperature[hottest_day]} °C)")
coldest_day = min(temperature, key=temperature.get)
print(f"Найхолодніший день: {coldest_day} ({temperature[coldest_day]} °C)")
