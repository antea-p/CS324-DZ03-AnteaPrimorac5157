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

def is_passed(course: str) -> None:
    if course in courses:
        grade = courses.get(course)
        if grade > 5:
            print(f"You passed {course} with {grade}.")
        else:
            print(f"You did NOT pass {course}!")
    else:
        print(f"Didn't find {course} in the dictionary!")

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
    is_passed(course)

if __name__ == "__main__":
    zadatak_1()