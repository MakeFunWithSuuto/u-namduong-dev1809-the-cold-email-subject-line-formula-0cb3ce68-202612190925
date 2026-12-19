import os

ENTRY = (
    "Formula: [Their company]'s [specific problem, with a number]: how [similar company] fixed theirs\n"
    "Example: Brightloop's 4-step signup: how Calendly fixed theirs"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
