def main():
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    print(f"Сложение: {a + b}")
    print(f"Вычитание: {a - b}")
    print(f"Умножение: {a * b}")
    if b == 0:
        print("Деление невозможно: делитель равен нулю")
    else:
        print(f"Деление: {a / b}")


if __name__ == "__main__":
    main()
