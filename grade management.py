from dataclasses import dataclass
from typing import Optional


@dataclass
class Student:
    """Represents a student with a name and list of grades."""
    name: str
    grades: list[float]

    def average(self) -> Optional[float]:
        """Return the average grade, or None if no grades exist."""
        if not self.grades:
            return None
        return sum(self.grades) / len(self.grades)

    def letter_grade(self) -> str:
        """Convert average grade to a letter grade."""
        avg = self.average()
        if avg is None:
            return "N/A"
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        return "F"


def main() -> None:
    students = [
        Student("Samridhi", [95, 88, 92]),
        Student("Rohan", [70, 65, 72]),
        Student("Empty", []),
    ]

    for student in students:
        avg = student.average()
        avg_display = f"{avg:.2f}" if avg is not None else "N/A"
        print(f"{student.name}: Average={avg_display}, Grade={student.letter_grade()}")


if __name__ == "__main__":
    main()
    