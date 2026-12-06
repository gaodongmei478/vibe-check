"""Write the machine-written warning label to /output/entry.txt.

One sentence, deadpan, filed by the machine that has been watching.
"""

import os

LINE = (
    "WARNING: This product includes a safety interlock because we watched you "
    "for a week and took notes."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
