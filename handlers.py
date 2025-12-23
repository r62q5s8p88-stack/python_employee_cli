"""
Presistence and file I/O

Handles reading and writing employee data to JSON and CSV
No business logic here
"""

import json
import csv
import os

""" Base directory to ensure correct file path """
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STAFF_FILE = os.path.join(BASE_DIR, "staff.json")


def json_save(filename, data):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            return True
    except Exception as e:
        print(f"FEL: {e}")
        return False


def json_load(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def json_to_csv(json_file, csv_file):
    data = json_load(json_file)
    if not data:
        return []

    keys = data[0].keys()

    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)


def csv_load(filename):
    try:
        with open(filename, "r", newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    except FileNotFoundError:
        return []
    

def csv_export_employees(data, filename):
    data = [emp.to_dict() for emp in data]
    if not data:
        return False
    
    fieldnames = data[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    return True
