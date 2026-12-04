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
      # Check the remaining coordinates on this row
      for d in range(1,min(col_cnt-c, row_cnt-r)):
        # If at a determinated displacement d we find a tree, check if we can form a square
        if(map[r][c+d] == '#' and map[r+d][c] == '#' and map[r+d][c+d] == '#'):
          square_count += 1
          # print(f"{((r,c),(r,c+d),(r+d,c),(r+d,c+d))}")

print(f"Answer: {square_count}")