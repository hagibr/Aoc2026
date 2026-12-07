# Read the input file and split it into list of buttons
file = open("05/input.txt")
buttons = file.readline().replace('\n','').replace('[', '').replace(']','').split()
file.close()
print(buttons)

# Function that executes an button instruction
def execute(value:int, instruction:str) -> int: 
  if "->" in instruction:
    A,B = instruction.split("->")
    return int(str(value).replace(A,B))
  elif '*' in instruction:
    A = int(instruction.replace('*',''))
    return value*A
  elif '/' in instruction:
    A = int(instruction.replace('/',''))
    return value//A
  elif "oct" in instruction:
    return int(oct(value).replace("0o",''))
  elif "bksp" in instruction:
    return value//10
  else:
    return 10*value + int(instruction)
  
numbers = set()
sum = 0

# Running every combination of 3 buttons
for b1 in buttons:
  value1 = execute(0, b1)
  for b2 in buttons:
    value2 = execute(value1, b2)
    for b3 in buttons:
      value3 = execute(value2, b3)
      if value3 not in numbers:
        numbers.add(value3)
        sum += value3

print(numbers)

print(f"Answer: {sum}")