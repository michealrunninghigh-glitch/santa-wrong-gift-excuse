import os
first = "Ho ho ho, sorry, kiddo — the elves filed your bike under your middle name, Gerald, "
os.makedirs("/output", exist_ok=True)
second = "and delivered it to the only other Gerald on my route: a goldfish."
open("/output/entry.txt", "w", encoding="utf-8").write(first + second + "\n")
