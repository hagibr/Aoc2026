# Read the input file and parse into a map of connected lights
file = open("06/input.txt")
manual = file.readlines()
file.close()

grid = dict()
for instruction in manual:
  str_L1, str_set = instruction.split('-')
  L1 = int(str_L1)
  L1_set = set([int(a) for a in str_set.split(',')])
  if L1 not in grid:
    grid[L1] = set()
  for L2 in L1_set:
    grid[L1].add(L2)
    if L2 not in grid:
      grid[L2] = set()
    grid[L2].add(L1)

print(len(grid), min(grid), max(grid))
# print(grid)
# There are IDs from 1 to 1680 and 2026, totalizing 1681

# OK, it's a 41x41 grid, totally connected, something like this:
# ( 1, 1) ( 1, 2)   ...   ( 1,40) ( 1,41)
# ( 2, 1) ( 2, 2)   ...   ( 2,40) ( 2,41)
#   ...     ...   (21,21)   ...     ...
# (40, 1) (40, 2)   ...   (40,40) (40,41)
# (41, 1) (41, 2)   ...   (40,41) (41,41)

# First, let's detect one edge and set its coordinates to (1,1)

top_left = None
coordinates = dict()

for g in grid:
  if len(grid[g]) == 2:
    top_left = g
    coordinates[g] = (1,1)
    break

# Now let's map the first row
rows = list()
rows.append(top_left)
current = grid[top_left].pop()
rows.append(current)
coordinates[current] = (1,2)
col = 3
while col < 42:
  for n in grid[current]:
    if n not in coordinates:
      if len(grid[n]) < 4:
        coordinates[n] = (1,col)
        col += 1
        current = n
        rows.append(current)
        break
row = 2
while row < 42:
  print(rows)
  next_row = list()
  col = 1
  for r in rows:
    for g in grid[r]:
      if g not in coordinates and g not in rows:
        next_row.append(g)
        coordinates[g] = (row,col)
        col += 1
        break
  row += 1
  rows = next_row

expected_l1 = (47,30)
expected_l2 = (29,59)
expected_l3 = (56,35)

print(f"1: {coordinates[1]}")
print(f"2: {coordinates[2]}")
print(f"3: {coordinates[3]}")
print(f"2026: {coordinates[2026]}")


# Offsetting all to put L1 at coordinates (0,0)
match1 = coordinates[1]
for g in coordinates:
  coordinates[g] = (coordinates[g][0] - match1[0], coordinates[g][1] - match1[1])

print("After offset: ")
print(f"1: {coordinates[1]}")
print(f"2: {coordinates[2]}")
print(f"3: {coordinates[3]}")
print(f"2026: {coordinates[2026]}")

# Rotating until L2 matches the expected position
match2 = (expected_l2[0] - expected_l1[0], expected_l2[1] - expected_l1[1])

match_rotation = None
c2 = coordinates[2]
for r in range(4):
  if c2[0] == match2[0] and c2[1] == match2[1]:
    match_rotation = r
  c2 = (-c2[1],c2[0])

if match_rotation is None:
  # Let's flip
  for g in coordinates:
    coordinates[g] = (coordinates[g][0], -coordinates[g][1])
  print("After flip Y: ")
  print(f"1: {coordinates[1]}")
  print(f"2: {coordinates[2]}")
  print(f"3: {coordinates[3]}")
  print(f"2026: {coordinates[2026]}")

  c2 = coordinates[2]
  for r in range(4):
    if c2[0] == match2[0] and c2[1] == match2[1]:
      match_rotation = r
      break
    c2 = (-c2[1],c2[0])

if match_rotation is not None:
  print(f"Rotations: {match_rotation}")
  for g in coordinates:
    for r in range(match_rotation):
      coordinates[g] = (-coordinates[g][1], coordinates[g][0])
  print("After rotation: ")
  print(f"1: {coordinates[1]}")
  print(f"2: {coordinates[2]}")
  print(f"3: {coordinates[3]}")
  print(f"2026: {coordinates[2026]}")

match3 = (expected_l3[0] - expected_l1[0], expected_l3[1] - expected_l1[1])

if match3[0] != coordinates[3][0] or match3[1] != coordinates[3][1]:
  # Let's flip
  for g in coordinates:
    coordinates[g] = (-coordinates[g][0], coordinates[g][1])
  print("After flip X: ")
  print(f"1: {coordinates[1]}")
  print(f"2: {coordinates[2]}")
  print(f"3: {coordinates[3]}")
  print(f"2026: {coordinates[2026]}")

# Now we must restore the offset accordingly to the expected L1
for g in coordinates:
  coordinates[g] = (coordinates[g][0] + expected_l1[0], coordinates[g][1] +expected_l1[1])

print("After offset: ")
print(f"1: {coordinates[1]} {coordinates[1] == expected_l1}")
print(f"2: {coordinates[2]} {coordinates[2] == expected_l2}")
print(f"3: {coordinates[3]} {coordinates[3] == expected_l3}")
print(f"2026: {coordinates[2026]}")

print(f"Answer: {coordinates[2026]}")
