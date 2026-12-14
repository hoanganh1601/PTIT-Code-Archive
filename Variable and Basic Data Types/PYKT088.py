import math

def sieve(num):
    prime = [True] * (num + 1)
    prime[0] = prime[1] = False
    for i in range(2, math.isqrt(num) + 1):
        if prime[i]:
            for j in range(i * i, num + 1, i):
                prime[j] = False
    
    arr = [i for i in range(num + 1) if prime[i]]
    return arr

if __name__ == '__main__':
    num = int(input())
    arr = sieve(math.isqrt(num))

    res = 0
    for i in range(len(arr)):
        # print(arr[i])
        if arr[i] ** 8 <= num:
            res += 1

        for j in range(i + 1, len(arr)):
            if (arr[i] * arr[j]) * (arr[i] * arr[j]) > num:
                break
            res += 1

    print(res)
            