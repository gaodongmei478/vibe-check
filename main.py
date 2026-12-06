"""Write the agents-vs-humans line to /output/entry.txt.

One line answering who out-earns whom by 2027.
"""

import os

LINE = "By 2027, agents will out-earn humans, and humans will call it passive income."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
