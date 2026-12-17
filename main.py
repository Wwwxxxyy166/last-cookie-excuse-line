import os

# Mercy, before Santa files the report.
ENTRY = """It was alone and making eye contact. I ended its suffering before Santa filed a missing-cookie report."""
LIMIT = 120

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
