from itertools import combinations

n, k = map(int, input().split())
arr = sorted(set(map(int, input().split())))

for x in combinations(arr, k):
    print(*x)
