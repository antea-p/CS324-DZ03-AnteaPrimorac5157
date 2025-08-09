import random

BROJ_INDEKSA = 5157

def zadatak3():
    m = BROJ_INDEKSA // 3
    number_dict = {}
    for i in range(m):
        number_dict[i] = random.uniform(51, 57)

    # kako je 5157 djeljiv sa 3, bit ce izvuceno 0 elemenata
    elements_to_extract = BROJ_INDEKSA % 3
    extracted_elements = random.choices(list(number_dict.values()), k = elements_to_extract)

    print(extracted_elements)
    return extracted_elements

if __name__ == "__main__":
    zadatak3()