import dis
import time

def count_bytecode(func):
    instructions = lookups = 0
    for instr in dis.get_instructions(func):
        instructions += 1
        if instr.opname.startswith("LOAD_"):
            lookups += 1
    return instructions, lookups

def writing(task, delay):
    time.sleep(delay)
    print("Writing:", task, delay)

def reading(task, delay):
    time.sleep(delay)
    print("Reading:", task, delay)

task = "Read"
delay = 2

writing(task, delay)
writing(task, delay)
writing(task, delay)

reading(task, delay)
reading(task, delay)
reading(task, delay)

writing(task, delay)

print("\nBytecode for BOTH functions:\n")

print("Writing function:")
dis.dis(writing)

print("\nReading function:")
dis.dis(reading)

writing_instructions, writing_lookups = count_bytecode(writing)
reading_instructions, reading_lookups = count_bytecode(reading)

total_instructions = writing_instructions + reading_instructions
total_lookups = writing_lookups + reading_lookups

print("\nRESULTS:")
print(f"Reading → Instructions: {reading_instructions}, Lookups: {reading_lookups}")
print(f"Writing → Instructions: {writing_instructions}, Lookups: {writing_lookups}")
print(f"Total Instructions: {total_instructions}")
print(f"Total Lookups (Both): {total_lookups}")