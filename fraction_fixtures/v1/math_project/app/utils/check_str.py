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
    parts = input_text.split("/")
    if len(parts) != 2:
        raise ValueError("Строка должна содержать ровно один разделитель '/'")
    left, right = (part.strip() for part in parts)
    if not left or not right:
        raise ValueError("Оба числа должны быть указаны")
    errors = [
        f"'{part}' не является корректным целым числом"
        for part in (left, right)
        if not INTEGER.fullmatch(part)
    ]
    if errors:
        raise ValueError(", ".join(errors))
    numerator = _parse_number(left, "Первое")
    denominator = _parse_number(right, "Второе")
    if numerator > denominator:
        left = right
    return f"{left}/{right}"
