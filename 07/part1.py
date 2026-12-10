# Read the input file and parse into a map of connected lights
file = open("07/input.txt")
instructions = file.readlines()
file.close()

# key is location name, value is the coordinates
coordinates = dict()

while "SHOVEL" not in coordinates:
  for inst in instructions:
    parts = inst.split()
    name = parts[0]
    if name not in coordinates:
      # X is at 123,456
      if parts[1] == "is" and parts[2] == "at":
        c_X = [int(c) for c in parts[3].split(",")]
        coordinates[name] = c_X
        print(f"{name}: {coordinates[name]}")
      # Y is -2,+8 from X
      elif parts[1] == "is" and parts[3] == "from":
        X = parts[4]
        if X in coordinates:
          c_offset = [int(c) for c in parts[2].split(",")]
          c_Y = [c_offset[0] + coordinates[X][0], c_offset[1] + coordinates[X][1]]
          coordinates[name] = c_Y
          print(f"{name}: {coordinates[name]} ({X} {coordinates[X]} + {c_offset})")
      # Z is between X and Y
      elif parts[1] == "is" and parts[2] == "between" and parts[4] == "and":
        X = parts[3]
        Y = parts[5]
        if X in coordinates and Y in coordinates:
          c_Z = [(coordinates[X][0] + coordinates[Y][0])//2, (coordinates[X][1] + coordinates[Y][1])//2]
          coordinates[name] = c_Z
          print(f"{name}: {coordinates[name]} (between {X}: {coordinates[X]} and {Y}: {coordinates[Y]})")

print(f"Answer: {coordinates["SHOVEL"]}")