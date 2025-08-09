import random

def zadatak2():
    random_numbers = [random.randint(1, 1000) for _ in range(5157)]
    print(*random_numbers, sep=', ')

    print("=" * 50)
    print("NAKON SORTIRANJA:")
    print("=" * 50)

    print(*sorted(random_numbers, reverse=True), sep=', ')

if __name__ == "__main__":
    zadatak2()