import random

def zadatak2():
    random_numbers = []

    for _ in range(5157):
        new_number = random.randint(1, 1000)
        random_numbers.append(new_number)

    for number in random_numbers:
        print(number)

    sorted_numbers = sorted(random_numbers, reverse=True)
    print("------------------------------------------")
    print("AFTER SORTING:")
    for number in sorted_numbers:
        print(number)

if __name__ == "__main__":
    zadatak2()