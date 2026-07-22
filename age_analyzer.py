"""Population Age Analyzer.

A command-line application that collects age data, validates user input,
and displays a statistical summary and age-group distribution.
"""

from __future__ import annotations

from statistics import mean, median


MIN_AGE = 1
MAX_AGE = 119
MIN_PARTICIPANTS = 10


def get_number_of_people() -> int:
    """Ask the user how many people will be included."""
    while True:
        try:
            number = int(
                input(
                    f"Enter the number of participants "
                    f"(minimum {MIN_PARTICIPANTS}): "
                )
            )
            if number >= MIN_PARTICIPANTS:
                return number

            print(
                f"The number of participants must be at least "
                f"{MIN_PARTICIPANTS}."
            )
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_valid_age(participant_number: int) -> int | None:
    """Read one valid age, or return None when the user types 'finish'."""
    while True:
        entry = input(
            f"Enter the age of participant {participant_number} "
            "(or type 'finish' to stop): "
        ).strip().lower()

        if entry in {"finish", "fin"}:
            return None

        try:
            age = int(entry)
        except ValueError:
            print("Invalid input. Enter a whole number or type 'finish'.")
            continue

        if MIN_AGE <= age <= MAX_AGE:
            return age

        print(f"Age must be between {MIN_AGE} and {MAX_AGE}.")


def collect_ages(number_of_people: int) -> list[int]:
    """Collect ages until the requested total is reached or the user stops."""
    ages: list[int] = []

    print("\nEnter each participant's age.")
    for participant_number in range(1, number_of_people + 1):
        age = get_valid_age(participant_number)

        if age is None:
            break

        ages.append(age)

    return ages


def calculate_age_groups(ages: list[int]) -> dict[str, int]:
    """Return the number of participants in each age group."""
    return {
        "Under 18": sum(age < 18 for age in ages),
        "18–30": sum(18 <= age <= 30 for age in ages),
        "31–50": sum(31 <= age <= 50 for age in ages),
        "51–60": sum(51 <= age <= 60 for age in ages),
        "Over 60": sum(age > 60 for age in ages),
    }


def create_bar(value: int, maximum: int, width: int = 20) -> str:
    """Create a simple text bar proportional to the largest group."""
    if maximum == 0:
        return ""

    bar_length = round((value / maximum) * width)
    return "█" * bar_length


def display_results(ages: list[int]) -> None:
    """Display the statistical summary and age distribution."""
    if not ages:
        print("\nNo ages were entered. There are no statistics to display.")
        return

    groups = calculate_age_groups(ages)
    largest_group = max(groups.values())

    print("\n" + "=" * 48)
    print("           POPULATION AGE ANALYZER")
    print("=" * 48)
    print(f"Total participants : {len(ages)}")
    print(f"Average age       : {mean(ages):.2f}")
    print(f"Median age        : {median(ages):.2f}")
    print(f"Youngest          : {min(ages)}")
    print(f"Oldest            : {max(ages)}")

    print("\nAge distribution")
    print("-" * 48)
    for group_name, amount in groups.items():
        bar = create_bar(amount, largest_group)
        print(f"{group_name:<10} | {bar:<20} {amount}")

    print("=" * 48)


def ask_to_run_again() -> bool:
    """Return True when the user wants to run another analysis."""
    while True:
        answer = input("\nWould you like to run another analysis? (y/n): ")
        answer = answer.strip().lower()

        if answer in {"y", "yes", "s", "si", "sí"}:
            return True
        if answer in {"n", "no"}:
            return False

        print("Please enter 'y' or 'n'.")


def main() -> None:
    """Run the application."""
    print("Welcome to the Population Age Analyzer.")

    while True:
        number_of_people = get_number_of_people()
        ages = collect_ages(number_of_people)
        display_results(ages)

        if not ask_to_run_again():
            print("\nThank you for using the Population Age Analyzer.")
            break


if __name__ == "__main__":
    main()
