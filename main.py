"""Write the rice cooker's line to /output/entry.txt.

One line from the appliance that has seen too much.
"""

import os

LINE = (
    "I've kept the same pot of rice warm since Tuesday — I'm beginning to think "
    "this isn't about rice."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
