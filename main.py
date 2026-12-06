"""Write the worst code-review sentence to /output/entry.txt.

One sentence, and the silence after it.
"""

import os

LINE = "It's fine in production — we just need to never restart it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
