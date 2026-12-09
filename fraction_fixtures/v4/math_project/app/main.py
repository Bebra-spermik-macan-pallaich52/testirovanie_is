from sys import argv

from app.utils.check_str import fix_wrong_result


def main():
    fraction = argv[1] if len(argv) > 1 else input("Введите дробь N/M: ")
    try:
        print(fix_wrong_result(fraction))
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
