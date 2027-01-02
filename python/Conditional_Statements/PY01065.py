def generate(s):
    arr = []
    
    for i in range(10, 100):
        tmp = str(i)
        if (s[0] == '?' or s[0] == tmp[0]) and (s[1] == '?' or s[1] == tmp[1]):
            arr.append(i)
    
    return arr

def solve(a, op, b, target):
    if op in ['*', '/']:
        return "WRONG PROBLEM!"
    
    A = generate(a)
    B = generate(b)
    C = set(generate(target))
    
    for x in A:
        for y in B:
            if op in ['+', '?'] and x + y in C:
                return f"{x} + {y} = {x + y}"
            elif op in ['-', '?'] and x - y in C:
                return f"{x} - {y} = {x - y}"
    
    return "WRONG PROBLEM!"

if __name__ == "__main__":
    test = int(input())
    for _ in range(test):
        a, op, b, _, target = input().split()
        print(solve(a, op, b, target))    