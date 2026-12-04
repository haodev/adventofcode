
from pathlib import Path

# file_path = Path(__file__).parent / "inputs/day4_input_test.txt"
file_path = Path(__file__).parent / "inputs/day4_input.txt"

### Part 1 ###
# with open(file_path, "r") as input_file:
#     barcodes = input_file.read().splitlines()
# # print(barcodes)

# total_instr = 0
# for code in barcodes:
#     for k in range(1, len(code)+1):
#         instruction = list(code[:k])
#         valid = True
#         # if k = 3, check code[0:3] [3:6], [6:9], [9:]
#         for i in range(k, len(code), k):
#             if i+k <= len(code):
#                 input = code[i:(i+k)]
#             else:
#                 input = code[i:]
#             for j in range(len(input)):
#                 current = instruction[j]
#                 new = input[j]
#                 if current == "?":
#                     instruction[j] = input[j] # update instruction
#                 elif new == "?" or current == new:
#                     continue
#                 else:
#                     valid = False
#                     break
#             if not valid:
#                 break
#         if valid: 
#             # print("".join(instruction))
#             total_instr += k
#             break

# print(total_instr)

### Part 2 ###
with open(file_path, "r") as input_file:
    code = "".join(input_file.read().splitlines())
# print(code)

for k in range(1, len(code)+1):
    instruction = list(code[:k])
    valid = True
    for i in range(k, len(code), k):
        if i+k <= len(code):
            input = code[i:(i+k)]
        else:
            input = code[i:]
        for j in range(len(input)):
            current = instruction[j]
            new = input[j]
            if current == "?":
                instruction[j] = input[j] # update instruction
            elif new == "?" or current == new:
                continue
            else:
                valid = False
                break
        if not valid:
            break
    if valid: 
        print("".join(instruction))
        print(k)
        break
