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
    if len(data) == 0:
        return 0  # Preventive maintenance: avoid division by zero
    total = 0
    for d in data:
        total += d["score"]
    return total / len(data)


def add_student(name: str, score: int) -> None:
    # Adaptive maintenance: replaced manual validation with a Pydantic
    # model (Student) for stronger, standardized data validation, and
    # updated type hints for Python 3.12 compatibility.
    validated = Student(name=name, score=score)
    students.append({"name": validated.name, "score": validated.score})


print("Current Students:", students)
print("Average Score:", average_score(students))