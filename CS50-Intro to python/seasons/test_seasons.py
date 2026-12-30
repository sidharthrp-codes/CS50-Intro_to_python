from datetime import date
from seasons import validate_date, convert_to_words
import pytest


def test_validate_date():
    assert validate_date("1999-01-01") == date(1999, 1, 1)
    assert validate_date("2020-06-15") == date(2020, 6, 15)


def test_invalid_date():
    with pytest.raises(ValueError):
        validate_date("January 1, 1999")
    with pytest.raises(ValueError):
        validate_date("1999-13-01")
    with pytest.raises(ValueError):
        validate_date("1999-02-30")


def test_convert_to_words():
    assert convert_to_words(365) == "Five hundred twenty-five thousand, six hundred minutes"
    assert convert_to_words(730) == "One million, fifty-one thousand, two hundred minutes"
