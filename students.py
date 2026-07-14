students = [
    {"name": "James", "score": 45},
    {"name": "Deborah", "score": 82},
]


def average_score(data):
    if len(data) == 0:
        return 0  # Preventive maintenance: avoid division by zero
    total = 0
    for d in data:
        total += d["score"]
    return total / len(data)


def add_student(name, score):
    # Corrective maintenance: validate input before adding.
    # Previously this function accepted any value, allowing empty
    # names or invalid (negative/non-numeric) scores to be added.
    if not name or not isinstance(name, str):
        raise ValueError("Student name must be a non-empty string.")
    if not isinstance(score, (int, float)) or score < 0:
        raise ValueError("Student score must be a non-negative number.")
    students.append({"name": name, "score": score})


print("Current Students:", students)
print("Average Score:", average_score(students))