# Discover shows purchases as positive and payments as negative so these are flipped.

from tracker.importers.helpers import to_cents, to_iso_date

HEADERS = ["Trans. Date", "Post Date", "Description", "Amount", "Category"]

def parse_row(row):
    return {
        "date": to_iso_date(row["Trans. Date"], "%m/%d/%Y"),
        "amount_cents": -to_cents(row["Amount"]),
        "description": row["Description"].strip(),
    }