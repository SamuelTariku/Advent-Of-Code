
coord: list[tuple[int, ...]] = []
with open("./input.txt") as file:
    for f in file:
        c = tuple(map(int, f.strip().split(",")))
        if len(c) > 2:
            print("input error")
        coord.append(c)


areas: list[int] = []
for i in range(len(coord)):
    for j in range(i+1, len(coord)):


        width = coord[i][0] - coord[j][0] + 1
        height = coord[i][1] - coord[j][1] + 1

        areas.append(width * height)

areas = sorted(areas)
print(f"Max: {max(areas)}")
