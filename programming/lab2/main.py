def main():
    raw = input("Введите числа через пробел: ").strip()
    if not raw:
        print("Список пуст.")
        return
    try:
        numbers = [float(item) for item in raw.split()]
    except ValueError:
        print("Ошибка: вводите только числа.")
        return
    print(f"Количество: {len(numbers)}")
    print(f"Сумма: {sum(numbers)}")
    print(f"Среднее: {sum(numbers) / len(numbers)}")
    print(f"Минимум: {min(numbers)}")
    print(f"Максимум: {max(numbers)}")


if __name__ == "__main__":
    main()
