from tracker.rules.categories import INCOME_KEYWORDS, account_type, category_hint, find_category, has_any
from tracker.rules.matching import is_person, looks_like_transfer, store_name

TRANSFER_LINKS = {"card_payment", "transfer", "venmo_cashout"}
MONEY_BACK_LINKS = {"reversal", "refund"}


def classify_row(txn, extra_keywords=(), saved_rules=None):
    """Return (kind, category) if a rule is sure about this row, or None."""
    if is_person(txn):
        return None

    # Your own saved answers come first. An expense rule only fits money going
    # out, and an income rule only fits money coming in.
    rule = (saved_rules or {}).get(store_name(txn["description"]))
    if rule and (rule[0] == "income") == (txn["amount_cents"] > 0):
        return rule

    if txn["amount_cents"] > 0:
        if account_type(txn["account"]) == "bank" and has_any(txn["description"], INCOME_KEYWORDS):
            return ("income", "income")
        return None

    category, sure = find_category(txn["description"], extra_keywords)
    return ("expense", category) if sure else None