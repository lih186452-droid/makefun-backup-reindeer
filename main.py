"""Write Santa's backup reindeer entry to the contest output file."""

from pathlib import Path

line = 'When Rudolph goes dark, Santa sends in his backup reindeer, Foghorn, to yell "ROOF! ROOF! CHIMNEY!"'
assert len(line) <= 160
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
