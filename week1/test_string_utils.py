import pytest
from string_utils import *

def test_count_vowels():
    assert count_vowels("Hello") == 2
    assert count_vowels("") == 0
    assert count_vowels("AEIOU") == 5

def test_reverse_string():
    assert reverse_string("abc") == "cba"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"

def test_is_palindrome():
    assert is_palindrome("racecar") is True
    assert is_palindrome("A man a plan a canal Panama") is True
    assert is_palindrome("hello") is False

def test_word_count():
    assert word_count("Hello World") == 2
    assert word_count("   ") == 0
    assert word_count("one") == 1

def test_capitalise_words():
    assert capitalise_words("hello world") == "Hello World"
    assert capitalise_words("a") == "A"
    assert capitalise_words("") == ""

def test_remove_duplicates():
    assert remove_duplicates("aaabbbcc") == "abc"
    assert remove_duplicates("aaaaa") == "a"
    assert remove_duplicates("") == ""

def test_exception_handling():
    with pytest.raises(TypeError):
        count_vowels(None)