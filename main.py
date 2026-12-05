import os

ENTRY = "Quantum fears \u2014 not broken fundamentals \u2014 flushed $3.6B of leverage as BTC tagged $42k; BTC reclaims $48,000 before Monday's US open."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
