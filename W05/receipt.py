import csv
from pathlib import Path

REQUEST_FILE_PATH = Path(__file__).parent / "request.csv"
PRODUCTS_FILE_PATH = Path(__file__).parent / "products.csv"

def main():
    products_dict = read_dictionary(PRODUCTS_FILE_PATH)
    request = read_list(REQUEST_FILE_PATH)
    print(products_dict)
    print()
    print("Requested Items")
    for item in request:
        product = products_dict[item[0]]
        print(f"{product[1]}: {item[1]} @ {product[2]}")

def read_dictionary(filename, key_column_index = 0):
    dictionary = {}
    with open(filename, "rt") as file:
            reader = csv.reader(file)
            next(reader)
            for line in reader:
                key = line[key_column_index]
                dictionary[key] = line
    return dictionary

def read_list(filename):
    list = []
    with open(filename, "rt") as file:
            reader = csv.reader(file)
            next(reader)
            for line in reader:
                list.append(line)
    return list

if __name__ == "__main__":
    main()