import csv
from pathlib import Path

FILE_PATH = Path(__file__).parent / "students.csv"

def main():
    student_dict = get_student_dict()
    id = 0
    try:
        id = str(input("What is the student ID: "))
        student = student_dict[id]
        print(student[1])
    except KeyError as key_err:
        print("Invalid ID Number")
        main()

def get_student_dict():
    student_dict = {}
    with open(FILE_PATH, "rt") as students_file:
            reader = csv.reader(students_file)
            next(reader)
            for line in reader:
                key = line[0]
                student_dict[key] = line
    return student_dict
                


if __name__ == "__main__":
    main()