from tracker.importers.helpers import clean_text, to_cents, to_iso_date

HEADERS = ["Details", "Posting Date", "Description", "Amount", "Type", "Balance", "Check or Slip #"]

def parse_row(row):
    if not row["Balance"].strip():
        return None
    return {
        "date": to_iso_date(row["Posting Date"], "%m/%d/%Y"),
        "amount_cents": to_cents(row["Amount"]),
        "description": clean_text(row["Description"]),
    }