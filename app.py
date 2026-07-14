"""
app.py
------
Main entry point for the SEN 401 SCM demo application.

Reads the student dataset from students.py, uses helper functions
from utils/helpers.py to compute statistics, and prints a simple
report to the console.

Run with:
    python app.py
"""

from students import students, add_student
from utils.helpers import highest_score, lowest_score, average_score


def print_report(data: list[dict]) -> None:
    """Print a simple formatted report of the student dataset."""
    print("=" * 40)
    print("STUDENT COURSE MANAGEMENT - DEMO REPORT")
    print("=" * 40)

    print("\nCurrent Students:")
    for student in data:
        print(f"  - {student['name']}: {student['score']}")

    top = highest_score(data)
    bottom = lowest_score(data)
    avg = average_score(data)

    print("\nStatistics:")
    print(f"  Highest score : {top['name']} ({top['score']})" if top else "  Highest score : N/A")
    print(f"  Lowest score  : {bottom['name']} ({bottom['score']})" if bottom else "  Lowest score  : N/A")
    print(f"  Average score : {avg:.2f}")
    print("=" * 40)


def main() -> None:
    # Demonstrate adding a new student before generating the report
    add_student("Tunde", 73)
    print_report(students)


if __name__ == "__main__":
    main()
