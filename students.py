"""
students.py
------------
Data module for the SEN 401 SCM demo application.

Holds the in-memory list of student records used by app.py.
Each student record is a dictionary with two attributes:
    - name  (str): the student's full name
    - score (int | float): the student's assessment score
"""

students = [
    {"name": "James", "score": 45},
    {"name": "Deborah", "score": 82},
    {"name": "Chinedu", "score": 67},
    {"name": "Amaka", "score": 91},
]


def add_student(name: str, score: float) -> None:
    """
    Add a new student record to the students list.

    Args:
        name (str): The student's name.
        score (float): The student's score.
    """
    students.append({"name": name, "score": score})
