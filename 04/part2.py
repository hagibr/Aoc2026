# Read the input file and parse it into a list barcodes
file = open("04/input.txt")
barcodes = file.readlines()
file.close()

# One single barcode
barcode = ""
for b in barcodes:
  barcode += b.replace('\n','')

# Worst case: the entire barcode length
instructions = len(barcode)
mask = None
# Let's go by increasing the mask length
for s in range(len(barcode)):
  # Creating the current mask
  start,end = 0,s+1
  mask = list(barcode[start:end])
  # First chunk
  start,end = start+s+1,end+s+1
  chunk = barcode[start:end]
  s_ok = True
  # Same analysis as part1
  while(len(chunk) > 0 and s_ok):
    for i in range(len(chunk)):
      if mask[i] == '?':
        if chunk[i] != '?':
          mask[i] = chunk[i]
      elif chunk[i] != '?' and mask[i] != chunk[i]:
        s_ok = False
        break
    start,end = start+s+1,end+s+1
    chunk = barcode[start:end]
  if s_ok:
    instructions = s+1
    break
# print(f"{barcode}:\n\n{"".join(mask)}")

print(f"Answer: {instructions}")