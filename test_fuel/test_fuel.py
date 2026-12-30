import pytest

from fuel import convert, gauge



def testc_incorrectval():
    with pytest.raises(ValueError):
        convert("cat/dog")
    with pytest.raises(ZeroDivisionError):
        convert("6/0")
    with pytest.raises(ValueError):
        convert("5/4")
    with pytest.raises(ValueError):
        convert("5/-4")
    with pytest.raises(ValueError):
        convert("-5/4")
def testc_correct():
    assert convert("1/4")==25
    assert convert("1/1")==100
    assert convert("99/100")==99
    assert convert("0/25")==0
    assert convert("1/2")==50
def testg_correct():
    assert gauge(100)=="F"
    assert gauge(99)=="F"
    assert gauge(1)=="E"
    assert gauge(0)=="E"
    assert gauge(50)=="50%"

