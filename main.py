"""Write the Moon restaurant review to /output/entry.txt.

One sentence, a star rating, and the two reasons for it.
"""

import os

LINE = (
    "Two stars: the view is spectacular, the atmosphere is literally zero, "
    "and the service hasn't been seen since 1972."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
