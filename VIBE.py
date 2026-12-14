#Nistosha Murray
#CIS261
#WK10 VIBE Coding

"""Student Grade Calculator using a list of student dictionaries."""

import math


DATA_FILE = "student_grades.txt"


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students():
    """Load student records, skipping malformed lines."""
    students = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id = fields[0].strip(), fields[1].strip()
                try:
                    test1, test2, test3 = map(float, fields[2:5])
                    if (
                        not name
                        or not student_id
                        or not all(
                            math.isfinite(score) and 0 <= score <= 100
                            for score in (test1, test2, test3)
                        )
                    ):
                        raise ValueError
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                average = calculate_average(test1, test2, test3)
                students.append(
                    {
                        "name": name,
                        "id": student_id,
                        "test1": test1,
                        "test2": test2,
                        "test3": test3,
                        "average": average,
                        "grade": calculate_grade(average),
                    }
                )
    except FileNotFoundError:
        print("No saved records found. Starting with an empty list.")
    except (OSError, UnicodeError) as error:
        print(f"Could not load {DATA_FILE}: {error}")
    return students


def save_students(students):
    """Save all student records in pipe-delimited format."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
        print(f"Student records saved to {DATA_FILE}.")
    except OSError as error:
        print(f"Could not save {DATA_FILE}: {error}")


def prompt_required_text(prompt):
    """Prompt for non-empty text without the file delimiter."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be empty.")
        elif "|" in value:
            print("Please do not use the | character.")
        else:
            return value


def prompt_score(prompt):
    """Prompt for a numeric test score from 0 to 100."""
    while True:
        try:
            score = float(input(prompt))
            if math.isfinite(score) and 0 <= score <= 100:
                return score
            print("Enter a score from 0 to 100.")
        except ValueError:
            print("Enter a valid number.")


def add_student(students):
    """Prompt for and add a student record."""
    name = prompt_required_text("Student name: ")
    student_id = prompt_required_text("Student ID: ")
    test1 = prompt_score("Test 1 score (0-100): ")
    test2 = prompt_score("Test 2 score (0-100): ")
    test3 = prompt_score("Test 3 score (0-100): ")
    average = calculate_average(test1, test2, test3)

    students.append(
        {
            "name": name,
            "id": student_id,
            "test1": test1,
            "test2": test2,
            "test3": test3,
            "average": average,
            "grade": calculate_grade(average),
        }
    )
    print(f"Added {name}: average {average:.2f}, grade {calculate_grade(average)}.")
    save_students(students)


def display_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("There are no student records to display.")
        return

    print(
        f"{'Name':<20} {'Student ID':<12} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>8} {'Grade':>5}"
    )
    print("-" * 76)
    for student in students:
        print(
            f"{student['name']:<20.20} {student['id']:<12.12} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>8.2f} "
            f"{student['grade']:>5}"
        )


def display_statistics(students):
    """Display the highest, lowest, and class average scores."""
    if not students:
        print("Class statistics are unavailable because there are no records.")
        return

    highest = max(students, key=lambda student: student["average"])
    lowest = min(students, key=lambda student: student["average"])
    class_average = sum(student["average"] for student in students) / len(students)
    print(f"Highest average: {highest['name']} ({highest['average']:.2f})")
    print(f"Lowest average:  {lowest['name']} ({lowest['average']:.2f})")
    print(f"Class average:   {class_average:.2f}")


def search_student(students):
    """Find and display records by an exact, case-insensitive name."""
    name = input("Enter the student name to search for: ").strip()
    matches = [
        student
        for student in students
        if student["name"].casefold() == name.casefold()
    ]
    if matches:
        display_students(matches)
    else:
        print(f"No student found with the name '{name}'.")


def main():
    """Run the interactive Student Grade Calculator."""
    students = load_students()
    while True:
        print("\nStudent Grade Calculator")
        print("1. Add a student")
        print("2. Display all students")
        print("3. Display class statistics")
        print("4. Search by student name")
        print("5. Save records")
        print("6. Exit")
        choice = input("Choose an option (or type ESC to exit): ").strip().lower()

        if choice in {"esc", "\x1b", "6"}:
            save_students(students)
            print("Goodbye!")
            break
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            save_students(students)
        else:
            print("Please choose an option from 1 to 6, or type ESC to exit.")


if __name__ == "__main__":
    main()
