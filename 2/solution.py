from pathlib import Path

file_path = Path(__file__).parent / "input_2.txt"

with open(file_path) as f:
    program = f.read().strip()

colors = "roygbv"

# ---------- Part 1 ----------
pos = 0
total = 0

for ch in program:
    target = colors.index(ch)
    dist = (target - pos) % 6
    if dist == 0:
        dist = 6
    total += dist
    pos = target

print("Part 1:", total)

# ---------- Part 2 ----------
counts = [0] * 6
for ch in program:                      
    counts[colors.index(ch)] += 1

pos = 0                                 
total = 0                              

for _ in range(len(program)):
    for d in range(6, 0, -1):           
        target = (pos + d) % 6
        if counts[target] > 0:
            counts[target] -= 1
            total += d
            pos = target
            break

print("Part 2:", total)