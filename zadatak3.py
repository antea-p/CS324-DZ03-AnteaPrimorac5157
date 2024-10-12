import random

def zadatak3():
    m = 5157 // 3
    number_dict = {i: random.uniform(51, 57) for i in range(m)}

    # kako je 5157 djeljiv sa 3, bit ce izvuceno 0 elemenata
    elements_to_extract = 5157 % 3
    extracted_elements = random.choices(list(number_dict.values()), k = elements_to_extract)

    print(extracted_elements)
    return extracted_elements

if __name__ == "__main__":
    assert zadatak3() == []