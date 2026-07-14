"""
utils/helpers.py
-----------------
Utility functions for working with the students dataset.

These are small, reusable helper functions kept separate from the
main application logic to follow good modular design (separation
of concerns).
"""

from typing import Optional


def highest_score(data: list[dict]) -> Optional[dict]:
    """
    Return the student record with the highest score.

    Args:
        data (list[dict]): List of student records.

    Returns:
        dict | None: The student with the highest score,
        or None if the list is empty.
    """
    if not data:
        return None
    return max(data, key=lambda student: student["score"])


def lowest_score(data: list[dict]) -> Optional[dict]:
    """
    Return the student record with the lowest score.

    Args:
        data (list[dict]): List of student records.

    Returns:
        dict | None: The student with the lowest score,
        or None if the list is empty.
    """
    if not data:
        return None
    return min(data, key=lambda student: student["score"])


def average_score(data: list[dict]) -> float:
    """
    Calculate the average score of all students.

    Args:
        data (list[dict]): List of student records.

    Returns:
        float: The average score, or 0 if the list is empty.
    """
    if not data:
        return 0
    total = sum(student["score"] for student in data)
    return total / len(data)
