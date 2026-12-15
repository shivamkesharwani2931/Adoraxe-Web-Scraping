
import csv
from datetime import date, timedelta
from pathlib import Path
from bs4 import BeautifulSoup


HTML_FILES = ["debug/page1.html", "debug/page2.html"]
OUTPUT_FILE = "output/searchiqs_records.csv"
TABLE_ID = "ctl00_ContentPlaceHolder1_grdResults"

COLUMNS = [
    "Party 1", "Party 2", "Type", "Book-Page",
    "Date", "Description", "Additional Description", "Related"
]


def get_search_dates():
    today = date.today()
    return (today - timedelta(days=80)).strftime("%m/%d/%Y"), today.strftime("%m/%d/%Y")


def extract_records(html):
    soup = BeautifulSoup(html, "lxml")
    table = soup.find("table", id=TABLE_ID)

    if table is None:
        raise ValueError("Results table not found.")

    rows = table.find_all("tr")
    headers = [cell.get_text(" ", strip=True) for cell in rows[0].find_all(["th", "td"])]

    positions = {}

    for column in COLUMNS:
        if column not in headers:
            raise ValueError("Column not found: " + column)
        positions[column] = headers.index(column)

    records = []

    for row in rows[1:]:
        cells = row.find_all("td", recursive=False)

        if not cells:
            continue

        record = {}

        for column in COLUMNS:
            position = positions[column]
            record[column] = cells[position].get_text(" | ", strip=True) if position < len(cells) else ""

        if any(record.values()):
            records.append(record)

    return records


def save_to_csv(records):
    Path(OUTPUT_FILE).parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(records)

    print("\nCSV saved:", OUTPUT_FILE)
    print("Total records:", len(records))


def main():
    from_date, to_date = get_search_dates()

    print("From Date:", from_date)
    print("To Date:", to_date)

    all_records = []

    for file_path in HTML_FILES:
        print("\nReading:", file_path)

        if not Path(file_path).exists():
            print("File not found:", file_path)
            return

        html = Path(file_path).read_text(encoding="utf-8")

        try:
            records = extract_records(html)
            print("Records extracted:", len(records))
            all_records.extend(records)

        except ValueError as error:
            print("Error:", error)
            return

    print("\nTotal records extracted:", len(all_records))
    save_to_csv(all_records)


if __name__ == "__main__":
    main()
