RAW_RECORDS: list[str] = [
    "  s101 | rahul sharma | 12,500 | paid  ",
    "S102|Ananya Patil|15000|PENDING",
    "s101 | RAHUL SHARMA | 12500 | paid",
    "  s103 | Rohan Deshmukh | 8,000 | Partial ",
    "s104 | Sneha Kulkarni | -500 | pending",
    "s105 | Vikram Joshi | twelve thousand | paid",
    "s106 | meera nair | 10000",
    "s107 | arjun verma | 18,000 |   Pending  ",
    "S108 | priya iyer | 0 | paid",
    "s109 |   karan   mehta | 22,500 | Paid",
]

valid_records = [] 
duplicates = [] 
errors = []

seen_ids = set() 
paid_ids = set() 
pending_ids = set() 
all_input_ids = set()

paid_total = 0
pending_total = 0

for line in RAW_RECORDS:
    parts = line.split("|")
    student_id = parts[0].strip().upper()
    all_input_ids.add(student_id)
    if len(parts) != 4:
        errors.append(f"Row skipped ({student_id}): expected 4 fields")
        continue
    name = " ".join(parts[1].split()).title()
    amount = parts[2].strip().replace(",","")
    try:
        amount = int(amount)
    except ValueError:
        errors.append(f"Row skipped ({student_id}): invalid amount '{amount}'")
        continue
    if amount <= 0:
        errors.append(f"Row skipped ({student_id}): invalid amount '{amount}'")
        continue
    status = parts[3].upper().strip()
    if status not in {"PAID","PENDING"}:
        errors.append(f"Row skipped ({student_id}): invalid status '{status}'")
        continue
print(errors)

