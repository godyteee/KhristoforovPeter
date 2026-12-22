import random

def bubble_sort(a):
    result = a.copy()
    comparisons = 0
    swaps = 0

    for end in range(len(result) - 1, 0, -1):
        for i in range(end):
            comparisons += 1
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swaps += 1

    return result, comparisons, swaps

def main():
    random.seed(42)
    numbers = [random.randint(0, 9999) for _ in range(5000)]
    ordered = sorted(numbers)
    repeats = [random.randint(0, 49) for _ in range(5000)]
    almost = ordered.copy()

    for _ in range(50):
        i = random.randint(0, len(almost) - 2)
        almost[i], almost[i + 1] = almost[i + 1], almost[i]

    data = {
        "A — случайные": numbers,
        "B — по возрастанию": ordered,
        "C — по убыванию": ordered[::-1],
        "D — почти по порядку": almost,
        "E — много повторов": repeats
    }

    n = len(numbers)
    print("Ожидается сравнений:", n * (n - 1) // 2)
    for name, items in data.items():
        result, comparisons, swaps = bubble_sort(items)
        print(name)
        print("Сравнения:", comparisons, "Обмены:", swaps)
        print("Проверка:", result == sorted(items))

if __name__ == "__main__":
    main()
