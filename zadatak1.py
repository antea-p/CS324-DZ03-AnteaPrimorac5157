from typing import Tuple

courses = {}

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Please enter a positive number.")
        except ValueError:
            print("Please enter a valid integer.")

def input_grade():
    while True:
        try:
            grade = int(input("Enter the grade (5-10): "))
            if 5 <= grade <= 10:
                return grade
            else:
                print("Grade must be between 5 and 10.")
        except ValueError:
            print("Please enter a valid integer.")

def is_passed(course_name: str) ->  Tuple[bool, int]: # (predmet_polozen, ocjena)
    if course_name not in courses:
        return False, 0
    grade = courses[course_name]
    return grade > 5, grade

def zadatak_1():
    try:
        number : int = get_positive_int("Enter the number of exams: ")

        # _ je throaway varijabla koju koristimo kad nam
        # ne treba trenutna vrijednost iteratora
        for _ in range(number):
            course_name = input("Enter the course name (e.g. CS324): ")
            grade = input_grade()
            courses[course_name] = grade
    except ValueError:
        print("Please enter a valid integer.")

    course = input("Enter the course name (e.g. CS324): ")
    passed, grade = is_passed(course)

    if grade == 0:
        print(f"Couldn't find {course} in the dictionary!")
    elif passed:
        print(f"You passed {course} with {grade}.")
    else:
        print(f"Sorry, you did NOT pass {course}")

    # print(f"Return value: ({passed}, {grade})")

if __name__ == "__main__":
    zadatak_1()