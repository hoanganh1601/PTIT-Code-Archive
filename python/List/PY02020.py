n = int(input())
arr = list(map(float, input().split())) 
minVal, maxVal = min(arr), max(arr)

total, cnt = 0, 0
for x in arr:
    if minVal < x < maxVal:
        total += x
        cnt += 1

print(f"{(total/cnt):.2f}")