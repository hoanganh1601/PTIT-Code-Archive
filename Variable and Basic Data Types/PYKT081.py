def check(arr):
    
    if len(arr) != 4:
        return False
    
    for x in arr:
        if not x.isdecimal():
            return False
        if int(x) < 0 or int(x) > 255:
            return False
    return True

test = int(input())
for _ in range(test):
    s = input()
    arr = s.split('.')
    
    if check(arr):
        print("YES")
    else:
        print("NO")