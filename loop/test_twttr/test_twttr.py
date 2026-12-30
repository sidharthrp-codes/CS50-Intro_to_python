import pytest


from twttr import shorten


def test_case():
    assert shorten("hello")=="hll"

def test_numbers():
    assert shorten("123")=="123"

def test_caps():
    assert shorten("Hello")=="Hll"

def test_e():
    assert shorten("Hello")=="Hll"
