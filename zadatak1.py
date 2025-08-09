from typing import Tuple

courses = {}

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Unesite pozitivan cijeli broj.")
        except ValueError:
            print("Unesite validan cijeli broj.")

def input_grade():
    while True:
        try:
            grade = int(input("Unesite ocjenu (5-10): "))
            if 5 <= grade <= 10:
                return grade
            print("Ocjena mora biti između 5 i 10.")
        except ValueError:
            print("Unesite validan cijeli broj.")

def is_passed(course_name: str) ->  Tuple[bool, int]: # (predmet_polozen, ocjena)
    if course_name not in courses:
        return False, 0
    grade = courses[course_name]
    return grade > 5, grade

def zadatak_1():
    try:
        number : int = get_positive_int("Unesite broj ispita: ")

        for _ in range(number):
            course_name = input("Unesite šifru predmeta (npr. CS324): ")
            grade = input_grade()
            courses[course_name] = grade
    except ValueError:
        print("Unesite validan cijeli broj.")

    print("=" * 30)

    course = input("Pretražite imenik po šifri predmeta (npr. CS324): ")
    passed, grade = is_passed(course)

    if grade == 0:
        print(f"U imeniku nije nađen {course}!")
    elif passed:
        print(f"Položili ste {course} za ocjenu {grade}.")
    else:
        print(f"Nažalost, niste položili {course}")

if __name__ == "__main__":
    zadatak_1()