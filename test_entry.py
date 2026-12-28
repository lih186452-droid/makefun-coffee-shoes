from pathlib import Path

expected = "I'm slow this Monday morning because my grinder caught a stone, and now every bean has to take its shoes off."
source = Path(__file__).with_name("main.py").read_text(encoding="utf-8")
assert expected in source
assert len(expected) <= 160
print("OK")
