from tracker.importers.helpers import clean_text, to_cents, to_iso_date

HEADERS = [
    "Transaction Date", "Posted Date", "Description", "Amount",
    "Card Last 4", "Name on Card", "Raw Merchant Name",
]


def parse_row(row):
    return {
        "date": to_iso_date(row["Transaction Date"], "%Y-%m-%d"),
        "amount_cents": -to_cents(row["Amount"]),
        "description": clean_text(row["Description"]),
    }
