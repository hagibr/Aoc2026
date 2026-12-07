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
# There are IDs from 1 to 1680 and 2026

# OK, it's a 41x41 grid, totally connected. Let's use this algorithm:
# Detect the ID of the 4 edges of the grid (initially 41x41)
# Using these edges, detect all the IDs from the border
# Remove the edges and the border
# Detect the ID of the 4 next edges of new grid now (39x39)
# .. and so on, until we converge into the 1x1 grid

for grid_size in range(41,1,-2):
  # Let's detect the 4 edges:
  edges = set()
  for g in grid:
    if len(grid[g]) == 2:
      edges.add(g)
  print(f"edges:{edges}")
  # Let's detect the borders:
  borders = set()
  # Start the borders with the elements adjacents to the edges
  for e in edges:
    borders = borders.union(grid[e])
  # Find all the other elements that are borders:
  new_borders = borders.copy()
  while True:
    for b in borders:
      for c in grid[b]:
        if len(grid[c]) == 3:
          new_borders.add(c)
    if len(new_borders) == len(borders):
      break
    borders = new_borders.copy()
  print(f"borders[len={len(borders)}: {borders}")
  # Now we reduce the order of the grid, detecting all the IDs connected to the borders
  to_reduce = set()
  for b in borders:
    for c in grid[b]:
      if c not in edges and c not in borders:
        to_reduce.add(c)
  # Detacching these from the current border
  for r in to_reduce:
    grid[r] = grid[r].difference(borders)

  # Removing the edges and borders, resulting on a smaller grid
  for e in edges:
    grid.pop(e)
  for b in borders:
    grid.pop(b)

# There must be only one element on the grid now
print(f"Answer: {grid.keys()}")