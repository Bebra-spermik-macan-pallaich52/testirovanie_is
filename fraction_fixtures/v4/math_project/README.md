# Math Project

`fix_wrong_result` принимает дробь `N/M`. Если `N > M`, функция возвращает `M/M`. Пробелы вокруг чисел удаляются. Оба числа должны быть в диапазоне от 1 до 2 147 483 647 (32-битный int).

## Структура

- `app/utils/check_str.py` — проверка и исправление дроби.
- `app/main.py` — запуск примера из консоли.
- `tests/conftest.py` — случайные и CSV-фикстуры.
- `tests/test_check_str.py` — параметризованные тесты.

## Установка в PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Команды запускаются из папки `math_project`.

```powershell
python -m app.main 11/10
python -m pytest -v
pytest tests/test_check_str.py -v
pytest tests/test_check_str.py -v -s
python -m pytest --cov=app/utils --cov-branch --cov-report=term-missing --cov-report=html:coverage_re
```

HTML-отчёт открывается в браузере из `coverage_re/index.html`.
