# SEN 401 - Student Course Management Demo (Lab 1: SCM Setup & Baseline)

## Project Structure

```
.
├── app.py               # Main entry point - runs the demo application
├── students.py          # Data module - holds student records and add_student()
├── utils/
│   └── helpers.py       # Utility functions: highest_score, lowest_score, average_score
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation (this file)
```

## Description of Each File

- **app.py**: The main script. Imports data from `students.py` and utility
  functions from `utils/helpers.py`, then prints a formatted report to the
  console showing all students and key statistics.
- **students.py**: Holds the in-memory `students` list (each record has a
  `name` and `score`) and the `add_student()` function for adding new records.
- **utils/helpers.py**: Contains reusable utility functions — `highest_score()`,
  `lowest_score()`, and `average_score()` — kept separate from the main app
  logic for modularity.
- **requirements.txt**: Lists project dependencies.

## How to Run

1. Clone the repository:
   ```
   git clone <your-repo-url>
   cd <repo-folder>
   ```
2. (Optional) Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run the application:
   ```
   python app.py
   ```

## Version

- **v1.0** — Initial baseline. Core modular structure established with
  student data, statistics helpers, and a working demo entry point.

## Author

Wave — SEN 401, Software Configuration Management and Maintenance
