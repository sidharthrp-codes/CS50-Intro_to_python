from um import count
import pytest


def test_punctuation_and_edges():
    assert count("um") == 1
    assert count("um?") == 1
    assert count("um, hello, um, world") == 2
    assert count("hello, um") == 1
    assert count("...um...") == 1


def test_case_insensitivity():
    assert count("Um, thanks for the album.") == 1
    assert count("UM... what?") == 1
    assert count("Um, thanks, um...") == 2


def test_words_containing_um():
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("instrumentation") == 0
    assert count("umbrella") == 0
    assert count("") == 0
