from pathlib import Path
import csv

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / Path('data')
RESULT_DIR = BASE_DIR / Path('result')
CHARTS_DIR = BASE_DIR / Path('charts')

def load_rows():
    rows = []

    with open(DATA_DIR / "source.csv", mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for raw in reader:
            year_text = raw["Year"].strip().replace(".0", "")

            if not year_text.isdigit():
                continue

            rows.append({
                "name": raw["Name"].strip(),
                "platform": raw['Platform'].strip(),
                "year": int(raw["Year"].strip()),
                "genre": raw['Genre'].strip(),
                "publisher": raw['Publisher'].strip(),
                "na_sales": float(raw['NA_Sales'].strip()),
                "eu_sales": float(raw['EU_Sales'].strip()),
                "jp_sales": float(raw['JP_Sales'].strip()),
                "other_sales": float(raw['Other_Sales'].strip()),
                "global_sales": float(raw['Global_Sales'].strip())
            })

    return rows