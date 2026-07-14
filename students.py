"""
students.py
------------
Student records module for SEN 401 Lab 2 (Software Maintenance Tasks).

This file has gone through four maintenance passes:
    - Corrective : fixed missing input validation in add_student()
    - Adaptive   : added Pydantic-based validation, Python 3.12 type hints
    - Perfective : added median_score() and cleaner console formatting
    - Preventive : refactored into clear functions with docstrings/comments
"""

from pydantic import BaseModel, PositiveInt, Field


class Student(BaseModel):
    """Schema used to validate a student's name and score before adding it."""
    name: str = Field(min_length=1)
    score: PositiveInt


students: list[dict] = [
    {"name": "James", "score": 45},
    {"name": "Deborah", "score": 82},
]


def average_score(data: list[dict]) -> float:
    """Return the average score, or 0 if the list is empty."""
    if len(data) == 0:
        return 0  # Preventive maintenance: avoid division by zero
    total = sum(d["score"] for d in data)
    return total / len(data)


def median_score(data: list[dict]) -> float:
    """Return the median score of all students, or 0 if the list is empty."""
    if len(data) == 0:
        return 0
    scores = sorted(d["score"] for d in data)
    mid = len(scores) // 2
    if len(scores) % 2 == 0:
        return (scores[mid - 1] + scores[mid]) / 2
    return scores[mid]


def add_student(name: str, score: int) -> None:
    """Validate and add a new student record using the Student schema."""
    validated = Student(name=name, score=score)
    students.append({"name": validated.name, "score": validated.score})


def print_report(data: list[dict]) -> None:
    """Print a formatted report of all students and key statistics."""
    print("Current Students:")
    for d in data:
        print(f"  {d['name']:<10} {d['score']:>5}")
    print(f"\nAverage Score : {average_score(data):.2f}")
    print(f"Median Score  : {median_score(data):.2f}")


if __name__ == "__main__":
    print_report(students)