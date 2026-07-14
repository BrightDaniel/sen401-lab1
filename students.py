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


def median_score(data: list[dict]) -> float:
    # Perfective maintenance: added statistic beyond the average.
    if len(data) == 0:
        return 0
    scores = sorted(d["score"] for d in data)
    mid = len(scores) // 2
    if len(scores) % 2 == 0:
        return (scores[mid - 1] + scores[mid]) / 2
    return scores[mid]


def add_student(name: str, score: int) -> None:
    validated = Student(name=name, score=score)
    students.append({"name": validated.name, "score": validated.score})


def print_report(data: list[dict]) -> None:
    # Perfective maintenance: replaced raw print() calls with a
    # formatted, aligned report.
    print("Current Students:")
    for d in data:
        print(f"  {d['name']:<10} {d['score']:>5}")
    print(f"\nAverage Score : {average_score(data):.2f}")
    print(f"Median Score  : {median_score(data):.2f}")


print_report(students)