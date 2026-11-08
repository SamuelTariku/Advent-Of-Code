import math


def calc_dist(junc1: tuple, junc2: tuple) -> float:
    return math.sqrt(((junc1[0]-junc2[0])**2) +
                     ((junc1[1]-junc2[1])**2) +
                     ((junc1[2]-junc2[2])**2))


boxes = []

with open("./input.txt", "r", encoding="utf8") as file:
    for line in file:
        x, y, z = line.split(",")
        boxes.append((int(x), int(y), int(z)))

print("Getting distances...")
dist_boxes = []
for i, box1 in enumerate(boxes):
    for box2 in boxes[i + 1:]:
        dist = calc_dist(box1, box2)
        dist_boxes.append((dist, box1, box2))

dist_boxes = sorted(dist_boxes)
circuts = []

print("Building circuts...")
for t, (dist, b1, b2) in enumerate(dist_boxes):
    if t == 1000:
        break
    is_found = False

    for c in circuts:
        if (b1 in c) or (b2 in c):

            c.add(b1)
            c.add(b2)
            is_found = True
            break
    if not is_found:
        circuts.append({b1, b2})

sizes = [len(i) for i in circuts]
print(sizes)
print(circuts)
total = 1
for s in sizes[:3]:
    total *= s

print(f"Total: {total}")
