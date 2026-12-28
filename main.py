from pathlib import Path

line = "I'm slow this Monday morning because my grinder caught a stone, and now every bean has to take its shoes off."
assert len(line) <= 160
assert line.strip() and line.splitlines() == [line]

output = Path("/output/entry.txt")
output.parent.mkdir(exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
