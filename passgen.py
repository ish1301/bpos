#!/usr/bin/env python3
"""
Generate users.csv with 1000 random usernames and passwords.
Username format: ish_<8 hex chars>
Password: 16 random characters (letters, digits, symbols)
"""

import csv
import random
import string

def generate_username():
    prefix = "ish_"
    suffix = ''.join(random.choices(string.hexdigits.lower(), k=8))
    return prefix + suffix

def generate_password(length=16):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choices(chars, k=length))

def main():
    output_file = "users.csv"
    num_records = 10000

    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["username", "password"])  # header

        for _ in range(num_records):
            writer.writerow([generate_username(), generate_password()])

    print(f"Created {output_file} with {num_records} records.")

if __name__ == "__main__":
    main()
