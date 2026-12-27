from pathlib import Path


def main():
    filename = input("Имя файла [sample.txt]: ").strip() or "sample.txt"
    try:
        text = Path(filename).read_text(encoding="utf-8")
    except OSError as error:
        print(f"Не удалось прочитать файл: {error}")
        return
    print(f"Строк: {len(text.splitlines())}")
    print(f"Слов: {len(text.split())}")
    print(f"Символов: {len(text)}")


if __name__ == "__main__":
    main()
