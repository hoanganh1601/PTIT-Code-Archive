import math
if __name__ == "__main__":
    n = int(input())
    arr = list(map(int, input().split()))
    arr.sort()
    
    for i in range(len(arr) - 1):
        for j in range(i + 1, len(arr)):
            if math.gcd(arr[i], arr[j]) == 1:
                print(arr[i], arr[j], sep = " ")    