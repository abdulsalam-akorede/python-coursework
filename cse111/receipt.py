# Author: Abdulsalam Akorede
# Purpose: Read product information and customer orders from CSV files,
# create a receipt, calculate subtotal, sales tax, and total amount due,
# then display a complete grocery store receipt.
#
# Creativity Enhancement:
# This program exceeds requirements by printing a coupon at the bottom
# of the receipt. The coupon is automatically generated using one of
# the products purchased by the customer and encourages future shopping.

import csv
from datetime import datetime


def read_dictionary(filename, key_column_index):
    """Read the contents of a CSV file into a compound dictionary."""
    products_dict = {}

    with open(filename, "rt") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            key = row[key_column_index]
            products_dict[key] = row

    return products_dict


def main():
    try:
        products_dict = read_dictionary("products.csv", 0)

        print("Abdulsalam's Grocery Store")

        subtotal = 0
        item_count = 0
        coupon_item = ""

        with open("request.csv", "rt") as request_file:
            reader = csv.reader(request_file)

            next(reader)

            for row in reader:
                product_num = row[0]
                quantity = int(row[1])

                product_info = products_dict[product_num]

                product_name = product_info[1]
                product_price = float(product_info[2])

                print(f"{product_name}: {quantity} @ {product_price:.2f}")

                subtotal += quantity * product_price
                item_count += quantity

                if coupon_item == "":
                    coupon_item = product_name

        sales_tax = subtotal * 0.06
        total = subtotal + sales_tax

        print()
        print(f"Number of Items: {item_count}")
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Sales Tax: {sales_tax:.2f}")
        print(f"Total: {total:.2f}")

        print()
        print("Thank you for shopping at the Abdulsalam's Grocery Store.")

        print()
        print("******** COUPON ********")
        print(f"Save 10% on your next purchase of {coupon_item}!")
        print("************************")

        current_date_time = datetime.now()
        print(current_date_time.strftime("%a %b %d %H:%M:%S %Y"))

    except FileNotFoundError as error:
        print("Error: missing file")
        print(error)

    except PermissionError as error:
        print("Error: permission denied")
        print(error)

    except KeyError as error:
        print("Error: unknown product ID in the request.csv file")
        print(error)


if __name__ == "__main__":
    main()