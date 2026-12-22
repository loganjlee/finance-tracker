from tracker.importers.helpers import to_cents, to_iso_date

HEADERS = ["Transaction Date", "Posted Date", "Card No.", "Description", "Category", "Debit", "Credit"]


def parse_row(row):
    if (row["Debit"] or "").strip():
        amount_cents = -to_cents(row["Debit"])   # money out
    else:
        amount_cents = to_cents(row["Credit"])   # money in (raises if this is blank too)

    return {
        "date": to_iso_date(row["Transaction Date"], "%Y-%m-%d"),
        "amount_cents": amount_cents,
        "description": row["Description"].strip(),
    }