from typing import Final

CONNECTIONS: Final[int] = 1000
boxes: list[tuple[int, int, int]] = []
with open("./test.txt", "r", encoding="utf8") as file:
    for line in file:
        x, y, z = map(int, line.strip().split(","))
        boxes.append((x, y, z))


def calc_dist(a: tuple[int, int, int], b: tuple[int, int, int]) -> float:
    # sqrt is unnessary since they are proportional
    return (
        ((a[0] - b[0]) ** 2)
        + ((a[1] - b[1]) ** 2)
        + ((a[2] - b[2]) ** 2)
    )


distances: list[tuple[float, int, int]] = []

for i, box1 in enumerate(boxes):
    for j in range(i + 1, len(boxes)):
        dist = calc_dist(box1, boxes[j])
        distances.append((dist, i, j))

print(*distances, sep="\n")
print(f"len(dist):{len(distances)}, len(boxes): {len(boxes)}")
