import os

# This script does one thing: it writes the single line below to entry.txt.
ENTRY = "November ETF outflows hit a record $6.2B; BTC retests $40,000 by Monday's US open."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
