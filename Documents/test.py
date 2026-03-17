#!/usr/bin/env python3

import csv
import random
import argparse
from datetime import datetime, timedelta
from pathlib import Path

# ---------------------------
# Configuration
# ---------------------------

COUNTRIES = [
    "India", "USA", "UK", "Germany", "Canada",
    "Australia", "Singapore", "UAE", "France", "Japan"
]

PRODUCT_IDS = [f"P{str(i).zfill(2)}" for i in range(1, 51)]
CUSTOMER_IDS = [f"C{str(i).zfill(3)}" for i in range(1, 1001)]

PRICE_RANGE = (50, 2000)
QUANTITY_RANGE = (1, 5)

BASE_TIME = datetime(2024, 1, 1, 10, 0, 0)


# ---------------------------
# Data Generator
# ---------------------------

def generate_orders(num_rows: int, seed: int = None):
    """
    Generate synthetic order records
    """

    if seed is not None:
        random.seed(seed)

    orders = []

    for i in range(num_rows):

        order_id = 1000 + i + 1
        customer_id = random.choice(CUSTOMER_IDS)
        product_id = random.choice(PRODUCT_IDS)

        quantity = random.randint(*QUANTITY_RANGE)
        price = random.randint(*PRICE_RANGE)

        timestamp = BASE_TIME + timedelta(seconds=random.randint(0, 86400 * 30))

        country = random.choice(COUNTRIES)

        orders.append([
            order_id,
            customer_id,
            product_id,
            quantity,
            price,
            timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            country
        ])

    return orders


# ---------------------------
# CSV Writer
# ---------------------------

def write_csv(file_path, data):

    headers = [
        "order_id",
        "customer_id",
        "product_id",
        "quantity",
        "price",
        "order_timestamp",
        "country"
    ]

    with open(file_path, "w", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data)


# ---------------------------
# CLI
# ---------------------------

def main():

    parser = argparse.ArgumentParser(
        description="Generate synthetic orders dataset"
    )

    parser.add_argument(
        "--rows",
        type=int,
        default=10000,
        help="Number of rows to generate (default: 10000)"
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Random seed for reproducibility"
    )

    args = parser.parse_args()

    output_file = Path.cwd() / "orders_raw.csv"

    print(f"Generating {args.rows} rows of order data...")

    data = generate_orders(args.rows, args.seed)

    write_csv(output_file, data)

    print(f"Dataset generated successfully")
    print(f"File saved at: {output_file.resolve()}")


if __name__ == "__main__":
    main()