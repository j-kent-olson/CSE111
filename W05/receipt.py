# I made it where at the end of the receipt, there is a coupon code for one of the purchased items. It is selected at random.

import csv
from random import randint
from pathlib import Path
from datetime import datetime

REQUEST_FILE_PATH = Path(__file__).parent / "request.csv"
PRODUCTS_FILE_PATH = Path(__file__).parent / "products.csv"
NOW = datetime.now()

def main():
    try:
        products_dict = read_dictionary(PRODUCTS_FILE_PATH)
        request = read_list(REQUEST_FILE_PATH)
        for item in request:
            product = products_dict[item[0]]
        print("Kent's Store")
        subtotal = 0
        for item in request:
            product = products_dict[item[0]]
            print(f"{product[1]} - {item[1]} x ${product[2]}")
            subtotal += (float(item[1]) * float(product[2]))
        print(f"Subtotal: ${subtotal:.2f}")
        print(f"Sales Tax: ${(subtotal * .06):.2f}")
        total = subtotal * 1.06
        print(f"Total: ${total:.2f}")
        print("Thank you for shopping at Kent's Store!")
        print(NOW.strftime("%m/%d/%Y %I:%M %p"))
        coupon_code = get_coupon(request)
        print(f"Your coupon is: {coupon_code}")
        
    except FileNotFoundError as file_not_found:
        print("[Errno 2] No such file or directory: 'products.csv'")
    except PermissionError as permission_error:
        print("Error: You do not have permission. Run this program again with proper permission.")
    except KeyError as key_error:
        print("Error: unknown product ID in the request.csv file")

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

def get_coupon(items_list):
    item_codes = []
    for item in items_list:
        item_codes.append(item[0])
    coupon_code = item_codes[randint(0, len(item_codes) - 1)]
    coupon_code = f"{coupon_code}50%"
    return coupon_code

if __name__ == "__main__":
    main()