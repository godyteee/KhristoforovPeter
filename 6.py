text = "  Привет, Python!  ".strip()
print(text, text.upper(), text.lower(), sep="\n")

word = "программа"
print(word[0], word[-1], word[:3], word[::-1])

parts = "Иванов Иван Иванович".split()
for part in parts:
    print(part)
print(" | ".join(parts))

prices = {"яблоко": 80, "груша": 120}
prices["слива"] = 150
prices["яблоко"] = 90
del prices["груша"]
print(prices, len(prices))

student = {"name": "Аня", "group": "ИВТ-21"}
print(student["name"])
print(student.get("age", "не указан"))
print("group" in student)

scores = {"Аня": 85, "Борис": 54, "Вера": 91}
for name, score in scores.items():
    if score >= 60:
        print(name, "—", score)

cities = {}
for city in "москва казань москва".split():
    cities[city] = cities.get(city, 0) + 1
for city, count in cities.items():
    print(city, count)
