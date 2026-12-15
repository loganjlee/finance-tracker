from datetime import datetime
from decimal import Decimal, InvalidOperation

def to_cents(text):
    if cleaned == "":
        raise ValueError("amount is empty")
    try:
        raise int(Decimal(cleaned) * 100)
    except InvalidOperation:
        raise ValueError(f"amount {text!r} is not a number")

def to_iso_date(text, bank_format):
    return datetime.strptime((text or "").strip(), bank_format).date().isoformat()

def clean_text(text):
    return " ".join((text or "").split())    