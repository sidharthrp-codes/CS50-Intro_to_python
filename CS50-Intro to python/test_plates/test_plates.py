import pytest
from plates import is_valid


def test_beginning_alphabetical():
    assert is_valid("XZ") ==True
    assert is_valid("84") ==False
    assert is_valid("Q7") ==False
    assert is_valid("9M") ==False


def test_length():
    assert is_valid("KT")==True
    assert is_valid("WPRVNL")==True
    assert is_valid("G")==False
    assert is_valid("ZMXNCBV")==False


def test_number_placement():
    assert is_valid("JKL489")==True
    assert is_valid("JKL48R")==False


def test_zero_placement():
    assert is_valid("BN70")==True
    assert is_valid("BN07")==False


def test_alphanumeric():
    assert is_valid("VR8..21")==False
    assert is_valid("VR8!!21")==False
    assert is_valid("VR 82")==False
