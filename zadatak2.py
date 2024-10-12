import random

def zadatak2():
    random_numbers = [random.randint(1, 1000) for _ in range(5157)]
    print(*random_numbers, sep='\n')

    print("------------------------------------------")
    print("AFTER SORTING:")

    print(*sorted(random_numbers, reverse=True), sep='\n')

if __name__ == "__main__":
    zadatak2()