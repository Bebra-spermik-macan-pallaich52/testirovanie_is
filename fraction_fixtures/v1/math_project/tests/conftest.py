import csv
import random
from pathlib import Path

import pytest


DATA_DIR = Path(__file__).parent / "data"


def _load_params(filename):
    with (DATA_DIR / filename).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter=";")
        next(reader)
        return [
            pytest.param(tuple(row), id=f"{index}: {row[0]!r}")
            for index, row in enumerate(reader, 1)
            if row
        ]


@pytest.fixture(scope="session", params=_load_params("positive_cases.csv"))
def positive_case(request):
    return request.param


@pytest.fixture(scope="session", params=_load_params("negative_cases.csv"))
def negative_case(request):
    return request.param


@pytest.fixture
def random_less_than():
    denominator = random.randint(2, 1000)
    numerator = random.randint(1, denominator - 1)
    fraction = f"{numerator}/{denominator}"
    return fraction, fraction


@pytest.fixture
def random_equal():
    number = random.randint(1, 1000)
    fraction = f"{number}/{number}"
    return fraction, fraction


@pytest.fixture
def random_greater_than():
    denominator = random.randint(1, 999)
    numerator = random.randint(denominator + 1, 1000)
    return f"{numerator}/{denominator}", f"{denominator}/{denominator}"
