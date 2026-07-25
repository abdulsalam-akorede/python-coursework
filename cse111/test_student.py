from student_examination_management import (
calculate_total,
calculate_average,
determine_status,
rank_students,
search_student
)
import pytest

def test_calculate_total():
    assert calculate_total([80, 70, 90, 75]) == 315
    assert calculate_total([0, 0, 0, 0]) == 0
    assert calculate_total([100, 100, 100]) == 300

def test_calculate_average():
    assert calculate_average(315, 4) == 78.75
    assert calculate_average(0, 4) == 0.0
    assert calculate_average(300, 3) == 100.0

def test_determine_status():
    assert determine_status(78.75) == "Pass"
    assert determine_status(49.9) == "Fail"
    assert determine_status(50.0) == "Pass"

def test_rank_students():
    students = [
    {"Name": "John", "Total": 200},
    {"Name": "Mary", "Total": 315},
    ]

    ranked = rank_students(students)

    assert ranked[0]["Name"] == "Mary"
    assert ranked[0]["Position"] == 1
    assert ranked[1]["Name"] == "John"
    assert ranked[1]["Position"] == 2

def test_search_student():
    students = [
    {"Name": "John"},
    {"Name": "Mary"}
    ]

    assert search_student(students, "John") == {"Name": "John"}
    assert search_student(students, "MARY") == {"Name": "Mary"}
    assert search_student(students, "Peter") is None

pytest.main(["-v", "--tb=line", "-rN", __file__])