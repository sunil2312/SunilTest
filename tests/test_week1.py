import math

import pytest

from week1 import day1_basics as d1
from week1 import day2_control_flow as d2
from week1 import day3_functions_strings as d3
from week1 import day4_collections as d4
from week1 import day5_files_errors as d5


def test_day1():
    assert d1.celsius_to_fahrenheit(100) == 212
    assert math.isclose(d1.area_of_circle(1), math.pi)
    with pytest.raises(ValueError):
        d1.area_of_circle(-1)
    assert d1.swap(1, 2) == (2, 1)
    assert d1.simple_interest(1000, 5, 2) == 100


def test_day2():
    assert d2.fizzbuzz(15)[-1] == "FizzBuzz"
    assert d2.fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert [n for n in range(20) if d2.is_prime(n)] == [2, 3, 5, 7, 11, 13, 17, 19]
    assert d2.grade(95) == "A" and d2.grade(59) == "F"
    with pytest.raises(ValueError):
        d2.grade(101)
    assert d2.sum_of_digits(-1234) == 10


def test_day3():
    assert d3.is_palindrome("A man, a plan, a canal: Panama")
    assert not d3.is_palindrome("hello")
    assert d3.count_vowels("Python Programming") == 4
    assert d3.reverse_words("a b  c") == "c b a"
    assert d3.capitalize_words("hELLO wORLD") == "Hello World"
    assert d3.factorial(5) == 120


def test_day4():
    assert d4.word_frequency("The cat, the hat!") == {"the": 2, "cat": 1, "hat": 1}
    assert d4.remove_duplicates([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert d4.second_largest([5, 5, 3, 1]) == 3
    assert d4.second_largest([7]) is None
    assert d4.merge_dicts({"a": 1}, {"a": 2, "b": 3}) == {"a": 3, "b": 3}
    assert d4.two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert d4.two_sum([1, 2], 10) is None


def test_day5(tmp_path):
    assert d5.safe_divide(1, 0) is None
    p = tmp_path / "data.json"
    assert d5.load_json(p, default=[]) == []
    d5.save_json({"x": 1}, p)
    assert d5.load_json(p) == {"x": 1}
    assert d5.count_lines(p) == 3
    csv_file = tmp_path / "grades.csv"
    csv_file.write_text("name,score\nAsha,90\nRavi,70\nAsha,80\nRavi,bad\n")
    assert d5.gradebook_averages(csv_file) == {"Asha": 85.0, "Ravi": 70.0}
