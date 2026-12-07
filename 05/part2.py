from functools import lru_cache

# Read the input file and split it into list of buttons
file = open("05/input.txt")
buttons = file.readline().replace('\n','').replace('[', '').replace(']','').split()
file.close()
print(buttons)

# Function that executes an button instruction. Limiting it to max 4 digits (9999).
@lru_cache # Memoization
def execute(value:int, instruction:str) -> int: 
  if "->" in instruction:
    A,B = instruction.split("->")
    return int(str(value).replace(A,B))
  elif '*' in instruction:
    A = int(instruction.replace('*',''))
    temp = value*A
    return temp if temp <= 9999 else value
  elif '/' in instruction:
    A = int(instruction.replace('/',''))
    return value//A
  elif "oct" in instruction:
    temp = int(oct(value).replace("0o",''))
    return temp if temp <= 9999 else value
  elif "bksp" in instruction:
    return value//10
  else:
    temp = 10*value + int(instruction)
    return temp if temp <= 9999 else value
  
numbers = set()

# First run: initializes with 0 and populates the possible values
for b in buttons:
  v = execute(0,b)
  numbers.add(v)

# Execute all instructions on every number of current set until we can't add more numbers
while True:
  numbers2 = numbers.copy()
  for n in numbers2:
    for b in buttons:
      v = execute(n,b)
      numbers.add(v)
  if len(numbers) == len(numbers2):
    break

print(numbers, len(numbers))

print(f"Answer: {sum(numbers)}")