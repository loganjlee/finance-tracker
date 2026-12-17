from tracker.importers.helpers import to_cents, to_iso_date

HEADERS = ["Transaction Date", "Post Date", "Description", "Category", "Type", "Amount", "Memo"]

def parse_row(row):
    return{
        "date": to_iso_date(row["Transaction Date"], "%m/&d/%Y"),
        "amount_cents": to_cents(row["Amount"]),
        "description": row["Description"].strip(),
    }