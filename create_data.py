import csv
import random

rows = [
    ["product", "price", "quantity", "date", "category", "seller", "city"],
    # Clean data
    ["Apple", "1.5", "10", "2024-01-01", "fruit", "Carlos", "Cali"],
    ["Banana", "0.8", "15", "2024-01-01", "fruit", "Maria", "Bogota"],
    ["Orange", "2.0", "8", "2024-01-02", "fruit", "Carlos", "Cali"],
    ["Mango", "3.0", "6", "2024-01-02", "fruit", "Luis", "Medellin"],
    ["Grape", "4.5", "5", "2024-01-03", "fruit", "Maria", "Bogota"],
    ["Watermelon", "5.0", "3", "2024-01-03", "fruit", "Luis", "Medellin"],
    ["Pineapple", "3.5", "7", "2024-01-04", "fruit", "Carlos", "Cali"],
    ["Strawberry", "6.0", "12", "2024-01-04", "fruit", "Maria", "Bogota"],

    # Inconsistent product names
    ["APPLE", "1.5", "8", "2024-01-05", "fruit", "Luis", "Medellin"],
    ["banana", "0.8", "20", "2024-01-05", "FRUIT", "Carlos", "Cali"],
    ["ORANGE", "2.0", "5", "2024-01-06", "Fruit", "Maria", "Bogota"],
    ["mango", "3.0", "4", "2024-01-06", "fruit", "Luis", "Medellin"],
    ["GRAPE", "4.5", "9", "2024-01-07", "fruit", "Carlos", "CALI"],
    ["watermelon", "5.0", "2", "2024-01-07", "fruit", "Maria", "BOGOTA"],
    ["pineapple", "3.5", "6", "2024-01-08", "FRUIT", "Luis", "Medellin"],
    ["STRAWBERRY", "6.0", "11", "2024-01-08", "fruit", "Carlos", "Cali"],

    # Missing prices
    ["Apple", "", "10", "2024-01-09", "fruit", "Maria", "Bogota"],
    ["Banana", "", "5", "2024-01-09", "fruit", "Luis", "Medellin"],
    ["Orange", "", "8", "2024-01-10", "fruit", "Carlos", "Cali"],
    ["Mango", "", "3", "2024-01-10", "fruit", "Maria", "Bogota"],

    # Negative quantities
    ["Apple", "1.5", "-5", "2024-01-11", "fruit", "Luis", "Medellin"],
    ["Banana", "0.8", "-3", "2024-01-11", "fruit", "Carlos", "Cali"],
    ["Orange", "2.0", "-1", "2024-01-12", "fruit", "Maria", "Bogota"],

    # Invalid quantities
    ["Grape", "4.5", "abc", "2024-01-12", "fruit", "Luis", "Medellin"],
    ["Watermelon", "5.0", "xyz", "2024-01-13", "fruit", "Carlos", "Cali"],

    # Wrong date formats
    ["Pineapple", "3.5", "4", "01/14/2024", "fruit", "Maria", "Bogota"],
    ["Strawberry", "6.0", "7", "15-01-2024", "fruit", "Luis", "Medellin"],
    ["Apple", "1.5", "9", "16 Jan 2024", "fruit", "Carlos", "Cali"],

    # Missing category
    ["Banana", "0.8", "14", "2024-01-17", "", "Maria", "Bogota"],
    ["Orange", "2.0", "6", "2024-01-17", "", "Luis", "Medellin"],
    ["Mango", "3.0", "8", "2024-01-18", "", "Carlos", "Cali"],

    # Missing seller
    ["Grape", "4.5", "5", "2024-01-18", "fruit", "", "Bogota"],
    ["Watermelon", "5.0", "3", "2024-01-19", "fruit", "", "Medellin"],

    # Missing city
    ["Pineapple", "3.5", "7", "2024-01-19", "fruit", "Maria", ""],
    ["Strawberry", "6.0", "10", "2024-01-20", "fruit", "Luis", ""],

    # Completely bad rows
    ["", "", "", "", "", "", ""],
    ["???", "abc", "xyz", "bad-date", "???", "???", "???"],
    ["Apple", "1.5", "10", "2024-01-21", "fruit", "Carlos", "Cali"],
    ["Banana", "0.8", "18", "2024-01-21", "fruit", "Maria", "Bogota"],
    ["Orange", "2.0", "9", "2024-01-22", "fruit", "Luis", "Medellin"],
    ["Mango", "3.0", "7", "2024-01-22", "fruit", "Carlos", "Cali"],
    ["Grape", "4.5", "4", "2024-01-23", "fruit", "Maria", "Bogota"],
    ["Watermelon", "5.0", "2", "2024-01-23", "fruit", "Luis", "Medellin"],
    ["Pineapple", "3.5", "5", "2024-01-24", "fruit", "Carlos", "Cali"],
    ["Strawberry", "6.0", "13", "2024-01-24", "fruit", "Maria", "Bogota"],
]

with open("sales_raw.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print(f"sales_raw.csv created with {len(rows) - 1} rows!")