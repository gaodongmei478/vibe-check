"""Write the codebase vibe line to /output/entry.txt.

One sentence, one naming scheme, and the folder that admits what the rewrite did not.
"""

import os

LINE = (
    "My codebase is a museum of abandoned enthusiasm: three state managers, "
    "two routers, and a folder called `new2` sitting next to `new2-final`."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
