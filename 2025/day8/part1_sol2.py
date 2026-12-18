
def calc_dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    return (
        ((a[0] - b[0]) ** 2)
        + ((a[1] - b[1]) ** 2)
        + ((a[2] - b[2]) ** 2)
    )


boxes: list[tuple[int, int, int]] = []
ITER = 1000
with open("./input.txt", "r", encoding="utf8") as file:
    for line in file:
        x, y, z = line.split(",")
        boxes.append((int(x), int(y), int(z)))

print("Getting distances...")
dist_boxes: list[tuple[float, tuple[int, int, int], tuple[int, int, int]]] = []
for i, box1 in enumerate(boxes):
    for box2 in boxes[i + 1 :]:
        dist = calc_dist(box1, box2)
        dist_boxes.append((dist, box1, box2))

# find the closest boxes
dist_boxes = sorted(dist_boxes)

# add all boxes to their own circut
circuts: list[set[tuple[int, int, int]]] = [{box} for box in boxes]

print("Building circuts...")



def find(value: tuple[int, int, int], circuts: list[set[tuple[int, int, int]]]) -> int | None:
    for i, c in enumerate(circuts):
        if value in c:
            return i
    return None

def merge(c1_index: int, c2_index: int, circuts: list[set[tuple[int, int, int]]]) -> int:
    if c1_index == c2_index:
        return c1_index
    circuts[c1_index] = circuts[c1_index] | circuts[c2_index]

    _ = circuts.pop(c2_index)    
    
    if c1_index > c2_index:
        return c1_index - 1
    else:
        return c1_index


class UnableToFindCircutException(Exception):
    pass

# print(*circuts, sep="\n")

for t, (dist, b1, b2) in enumerate(dist_boxes):
    if t == ITER:
        break

    c1 = find(b1, circuts)

    if c1 == None:
        print(f"unable to find c1: {b1}")
        raise UnableToFindCircutException

    c2 = find(b2, circuts)
    if c2 == None:
        print(f"unable to find c2: {b2}")
        raise UnableToFindCircutException

    # print(t, (dist, b1, b2), c1, c2)
    # print(*circuts, sep="\n")
    # print(f"{t} - ({c1}){circuts[c1]} and ({c2}){circuts[c2]}")
    cnew = merge(c1, c2, circuts)

    # print(f"    Merged({len(circuts[cnew])}): {circuts[cnew]} ")

# print(*circuts, sep="\n")


sizes = sorted([len(i) for i in circuts], reverse=True)
print(sizes)
total = 1
for s in sizes[:3]:
    print("sizes:", s)
    total *= s

print(f"Total: {total}")
