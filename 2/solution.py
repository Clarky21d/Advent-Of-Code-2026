from pathlib import Path

file_path = Path(__file__).parent / "input_2.txt"

with open(file_path) as f:
    program = f.read().strip()

colors = "roygbv"
pos = 0        
total = 0

for ch in program:
    target = colors.index(ch)
    dist = (target - pos) % 6
    if dist == 0:
        dist = 6
    total += dist
    pos = target

print(total)