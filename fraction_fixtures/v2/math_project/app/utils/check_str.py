import re


INT_MAX = "2147483647"
INTEGER = re.compile(r"[+-]?[0-9]+")


def _parse_number(part: str, position: str) -> int:
    digits = part.lstrip("+-").lstrip("0")
    if part.startswith("-") or not digits:
        raise ValueError(f"{position} число должно быть положительным")
    if (len(digits), digits) > (len(INT_MAX), INT_MAX):
        raise ValueError("Число превышает максимальное значение int (2147483647)")
    return int(digits)


def fix_wrong_result(input_text: str) -> str:
    if not isinstance(input_text, str) or not input_text.strip():
        raise ValueError("Строка не может быть пустой")
    if input_text.count("/") != 1:
        raise ValueError("Строка должна содержать ровно один разделитель '/'")
    left, right = map(str.strip, input_text.split("/"))
    if not left or not right:
        raise ValueError("Оба числа должны быть указаны")
    numbers = (left, right)
    invalid = [part for part in numbers if INTEGER.fullmatch(part) is None]
    if invalid:
        raise ValueError(", ".join(f"'{value}' не является корректным целым числом" for value in invalid))
    numerator, denominator = (_parse_number(part, label) for part, label in zip(numbers, ("Первое", "Второе")))
    return "/".join((right if numerator > denominator else left, right))
