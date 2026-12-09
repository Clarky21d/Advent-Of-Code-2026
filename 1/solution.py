with open("input.txt") as f:
    data = [int(line) for line in f.read().split()]

count = {}
for item_id in data:
    if item_id in count:
        count[item_id] += 1
    else:
        count[item_id] = 1

sorted_count = sorted(count.items(), key=lambda x: x[1], reverse=True)

product = 1
for item_id, c in sorted_count[:3]:
    product *= item_id

print(product)

sorted_count = sorted(count.items(), key=lambda x: x[1], reverse=False)

product = 1
for item_id, c in sorted_count[:3]:
    product *= item_id

print(product)