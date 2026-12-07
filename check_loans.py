import csv
from datetime import datetime

def check_row(row):
    """Return (clean_row, None) when the row is good, or (None, reason) when it is not."""
    try:
        amount = float(row["amount"])
    except ValueError:
        return None, f"amount is not a number: {row['amount']!r}"
    if amount <= 0:
        return None, "amount must be more than 0"
    try:
        datetime.strptime(row["date"], "%Y-%m-%d")
    except ValueError:
        return None, f"date is not like 2026-11-18: {row['date']!r}"
    return {**row, "amount": amount}, None
good, bad = [], []
with open("loans.csv", newline="") as f:
    for row in csv.DictReader(f):
        clean, reason = check_row(row)
        if clean:
            good.append(clean)
        else:
            bad.append({**row, "reason": reason})

with open("clean_loans.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["loan_id", "member", "amount", "date"]); w.writeheader(); w.writerows(good)
with open("rejects.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["loan_id", "member", "amount", "date", "reason"]); w.writeheader(); w.writerows(bad)

print(f"Rows read: {len(good) + len(bad)}, good: {len(good)}, bad: {len(bad)}")
for b in bad:
    print("  rejected loan", b["loan_id"], "-", b["reason"])
