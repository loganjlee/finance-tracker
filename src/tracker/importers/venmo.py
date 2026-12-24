# first 2 rows contain titles instead of column names and the first column doesn't have a name. 
# transaction amounts include positive/negative signs.
# transaction dates include both the date and time. 
# the sender or recipient's name and the transaction note are recorded and saved so phase 2 of the project can use such information to distinguish reimbursements, personal payments, gifts, etc.

from tracker.importers.helpers import clean_text, to_cents, to_iso_date

HEADERS = [
    "", "ID", "Datetime", "Type", "Status", "Note", "From", "To",
    "Amount (total)", "Amount (tip)", "Amount (tax)", "Amount (fee)",
    "Tax Rate", "Tax Exempt", "Funding Source", "Destination",
    "Beginning Balance", "Ending Balance", "Statement Period Venmo Fees",
    "Terminal Location", "Year to Date Venmo Fees", "Disclaimer",
]


def parse_row(row):
    if not row["ID"].strip():
        return None  # balance or summary line
    if row["Status"].strip() not in ("Complete", "Issued"):
        return None  # pending, failed or cancelled

    amount_cents = to_cents(row["Amount (total)"])
    kind = row["Type"].strip()

    if row["From"].strip() or row["To"].strip():
        # Money out: the other person is "To". Money in: they're "From".
        counterparty = clean_text(row["To"] if amount_cents < 0 else row["From"])
        direction = "to" if amount_cents < 0 else "from"
        description = f"{kind} {direction} {counterparty}"
    else:
        # Cashing out to the bank: no person involved.
        counterparty = None
        description = f"{kind} to {clean_text(row['Destination'])}"

    return {
        "date": to_iso_date(row["Datetime"], "%Y-%m-%dT%H:%M:%S"),
        "amount_cents": amount_cents,
        "description": description,
        "counterparty": counterparty,
        "note": clean_text(row["Note"]) or None,
    }
