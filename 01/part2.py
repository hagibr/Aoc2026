# Read the input file and parse it into a list of ids
file = open("01/input.txt")
lines = file.readlines()
file.close()
id_list = [int(line) for line in lines]
#print(id_list)

# Create a dict with id as key and counter as value. Keep accumulating when finds the same id.
counts = dict()
for id in id_list:
  if id not in counts:
    counts[id] = 1
  else:
    counts[id] += 1

# Retrieve the list of ids, sorted by counter value (increasing)
sorted_ids = sorted(counts, key=counts.get, reverse=False)

# Calculate the product of the 3 least common ids
product = 1
for i in range(3):
  print(sorted_ids[i], counts[sorted_ids[i]])
  product *= sorted_ids[i]

print(f"Answer: {product}")