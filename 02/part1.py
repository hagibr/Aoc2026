# Read the input file to retrieve the program
file = open("02/input.txt")
program = file.readline().replace('\n', '')
file.close()

repeating_pattern = "roygbv"

# Creating a distance map, which key is the pair of sequential instructions
distances = dict()
distances[('r','o')] = 1
distances[('r','y')] = 2
distances[('r','g')] = 3
distances[('r','b')] = 4
distances[('r','v')] = 5
distances[('r','r')] = 6

distances[('o','y')] = 1
distances[('o','g')] = 2
distances[('o','b')] = 3
distances[('o','v')] = 4
distances[('o','r')] = 5
distances[('o','o')] = 6

distances[('y','g')] = 1
distances[('y','b')] = 2
distances[('y','v')] = 3
distances[('y','r')] = 4
distances[('y','o')] = 5
distances[('y','y')] = 6

distances[('g','b')] = 1
distances[('g','v')] = 2
distances[('g','r')] = 3
distances[('g','o')] = 4
distances[('g','y')] = 5
distances[('g','g')] = 6

distances[('b','v')] = 1
distances[('b','r')] = 2
distances[('b','o')] = 3
distances[('b','y')] = 4
distances[('b','g')] = 5
distances[('b','b')] = 6

distances[('v','r')] = 1
distances[('v','o')] = 2
distances[('v','y')] = 3
distances[('v','g')] = 4
distances[('v','b')] = 5
distances[('v','v')] = 6

# Begin at red
last_instruction = 'r'
total_distance = 0

# Accumulate the total distance
for instruction in program:
  total_distance += distances[(last_instruction, instruction)]
  last_instruction = instruction

print(f"Answer: {total_distance}")
