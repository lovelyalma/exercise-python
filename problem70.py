import sys
import csv
from openpyxl import Workbook

def main():
    if len(sys.argv) != 3:
        print("Usage: python csv2xls.py input.csv output.xlsx")
        sys.exit(1)

    csv_file = sys.argv[1]
    xls_file = sys.argv[2]

    wb = Workbook()
    ws = wb.active

    with open(csv_file, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            ws.append(row)

    wb.save(xls_file)
    print(f"Saved {xls_file}")

if __name__ == "__main__":
    main()
