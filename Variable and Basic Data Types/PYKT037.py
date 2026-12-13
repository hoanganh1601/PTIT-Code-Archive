digit = ""
for i in range(10):
    digit += str(i)
for i in range(26):
    digit += chr(ord('A') + i)

def convert(num, b):
    res = ""
    while num > 0:
        res += digit[num % b]
        num //= b
    
    return res[::-1]

if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        n, k = map(int, input().split())
        print(convert(n, k))