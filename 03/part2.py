# Read the input file to read the forest map
file = open("03/input.txt")
map = file.readlines()
file.close()

# print(map)

# Just count the rows and columns
row_cnt = len(map)
col_cnt = len(map[0])

square_count = 0

# Let's iterate the coordinates
for r in range(row_cnt-1):
  for c in range(col_cnt-1):
    # Found a tree
    if(map[r][c] == '#'):
      # Let's rotate by giving some displacements in rows and columns
      for dr in range(0,row_cnt-r):
        for dc in range(1,col_cnt-c):
          # First displacement: can change row and will change column
          if((0 <= r+dr < row_cnt) and (0 <= c+dc < col_cnt) and map[r+dr][c+dc] == '#' and
            # Second displacement: apply same rotation
            (0 <= r+dr+dc < row_cnt) and (0 <= c+dc-dr < col_cnt) and map[r+dr+dc][c+dc-dr] == '#' and
            # Third displacement: invert the rotation
            (0 <= r+dc < row_cnt) and (0 <= c-dr < col_cnt) and map[r+dc][c-dr] == '#'):
            square_count += 1
              # print(f"{((r,c),(r,c+d),(r+d,c),(r+d,c+d))}")

print(f"Answer: {square_count}")