from itertools import permutations

s = input()
for x in permutations(s):
    print("".join(x))