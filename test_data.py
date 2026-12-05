
import csv

with open("opportunities.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    print("CSV column names:")
    print(reader.fieldnames)

    opportunities = list(reader)

print("\nTotal opportunities:", len(opportunities))

