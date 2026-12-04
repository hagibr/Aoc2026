# Read the input file and parse it into a list barcodes
file = open("04/input.txt")
barcodes = file.readlines()
file.close()

total_instructions = 0

# Process each barcode
for b in barcodes:
  barcode = b.replace('\n','')
  # First we assume the worse case, the length of the barcode
  instructions = len(barcode)
  mask = None
  # Now let's process the barcode, testing possible masks
  for s in range(len(barcode)):
    # Select the mask
    start,end = 0,s+1
    mask = list(barcode[start:end])
    start,end = start+s+1,end+s+1
    # First chunk for this barcode
    chunk = barcode[start:end]
    s_ok = True
    # Let's test if the mask fit the chunk
    while(len(chunk) > 0 and s_ok):
      # Using length of chunk because it can be smaller than our mask
      for i in range(len(chunk)):
        # If mask is '?' and chunk isn't, we replace the mask
        if mask[i] == '?':
          if chunk[i] != '?':
            mask[i] = chunk[i]
        # If mask isn't '?' and chunk is not the same, this entire mask fail
        elif chunk[i] != '?' and mask[i] != chunk[i]:
          s_ok = False
          break
      # Next chunk...
      start,end = start+s+1,end+s+1
      chunk = barcode[start:end]

    # If this mask is ok, we use its length
    if s_ok:
      instructions = s+1
      print(f"{barcode}: {"".join(mask)}")
      break
    
  total_instructions += instructions

print(f"Answer: {total_instructions}")