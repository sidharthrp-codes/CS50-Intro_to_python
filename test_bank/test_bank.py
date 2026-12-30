import pytest


from bank import value




def test_0():
    assert value("hello")==0

def test_20():
    assert value("hey")==20


def test_100():
    assert value("What's happening?")==100



def test_case_insensitivity():
    assert value("HELLO") == 0

