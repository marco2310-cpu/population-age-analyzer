# Population Age Analyzer

A command-line Python application that collects participant ages, validates
user input, and generates a clear statistical summary.

This project began as an introductory university programming exercise and was
refactored into a modular application with reusable functions, stronger input
validation, and a cleaner command-line interface.

## Features

- Collects age data from multiple participants
- Requires at least 10 planned participants
- Accepts ages from 1 to 119
- Allows the user to finish data entry early
- Calculates:
  - Total participants
  - Average age
  - Median age
  - Youngest participant
  - Oldest participant
- Displays age-group distribution with text-based bars
- Handles invalid input without crashing
- Allows multiple analyses in one session

## Technologies

- Python 3
- Python standard library
- `statistics` module

## Skills Demonstrated

- Functions and modular programming
- Lists and dictionaries
- Loops and conditional logic
- Exception handling
- Input validation
- Basic statistical analysis
- Type hints
- Code documentation
- Command-line interface design

## Run the Project

1. Install Python 3.
2. Clone or download this repository.
3. Open a terminal inside the project folder.
4. Run:

```bash
python age_analyzer.py
```

No external packages are required.

## Example Output

```text
================================================
           POPULATION AGE ANALYZER
================================================
Total participants : 10
Average age       : 31.80
Median age        : 27.50
Youngest          : 14
Oldest            : 68

Age distribution
------------------------------------------------
Under 18   | █████                1
18–30      | ████████████████████ 4
31–50      | ███████████████      3
51–60      | █████                1
Over 60    | █████                1
================================================
```

## Project Background

The original version collected ages and calculated the number of minors,
adults between 18 and 60, people over 60, and the average age. The improved
version preserves that core logic while adding modularity, median/minimum/
maximum calculations, clearer validation, reusable functions, and a more
professional interface.

## Author

Marco Andre Bazurto Ordoñez
