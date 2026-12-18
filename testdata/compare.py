#!/usr/bin/env python3

import csv
import sys


def read_csv(filename):
    """Read a CSV file and return a dictionary indexed by EAN."""
    products = {}

    with open(filename, "r", newline="", encoding="latin-1") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or "EAN" not in reader.fieldnames:
            raise ValueError(f"{filename}: Missing 'EAN' column")

        for row in reader:
            ean = (row.get("EAN") or "").strip()

            if not ean:
                continue

            products[ean] = {
                key: (value or "").strip()
                for key, value in row.items()
                if key is not None
            }

    return products


def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} new.csv main.csv")
        sys.exit(1)

    new_file = sys.argv[1]
    main_file = sys.argv[2]

    new_products = read_csv(new_file)
    main_products = read_csv(main_file)

    print(f"Predict CSV:  {len(new_products)} products")
    print(f"Masterdata CSV: {len(main_products)} products")
    print()

    matched = 0
    not_found = 0
    identical = 0
    different = 0

    compared_columns = [
        "EAN",
        "Quantity",
        "Unit of measure",
        "Cluster Quantity",
        "Packaging Type",
        "Produce Type",
        "Product Type",
        "Attribute 1",
        "Attribute 2",
        "Brand",
    ]
    for ean, new_row in new_products.items():

        if ean not in main_products:
            print(f"[NOT FOUND] EAN: {ean}")
            not_found += 1
            continue

        matched += 1
        main_row = main_products[ean]

        # Compare every column except EAN.
        differences = []

        for column, new_value in new_row.items():
            if column not in compared_columns:
                continue

            main_value = main_row.get(column, "")

            if (new_value.lower() != main_value.lower()) and not (new_value == "None" and main_value == ""):
                differences.append(
                    f"  {column}: "
                    f"Predict={new_value!r}, Guessable truth={main_value!r}"
                )

        if differences:
            print(f"[DIFFERENT] EAN: {ean}")
            print("\n".join(differences))
            different += 1
        else:
            # print(f"[IDENTICAL] EAN: {ean}")
            identical += 1

    print("\n--- Summary ---")
    print(f"Products in new CSV: {len(new_products)}")
    print(f"Matching EANs:       {matched}")
    print(f"Identical products:  {identical}")
    print(f"Different products:  {different}")
    print(f"EANs not found:      {not_found}")


if __name__ == "__main__":
    main()