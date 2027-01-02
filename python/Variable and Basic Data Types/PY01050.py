def generate(tmp, n, cntA, cntB, cntC, res):
    length = len(tmp)

    if length >= 3 and cntA > 0 and cntA <= cntB <= cntC:
        res[length].append(tmp)

    if length == n:
        return

    generate(tmp + 'A', n, cntA + 1, cntB, cntC, res)
    generate(tmp + 'B', n, cntA, cntB + 1, cntC, res)
    generate(tmp + 'C', n, cntA, cntB, cntC + 1, res)

if __name__ == '__main__':
    n = int(input())
    res = [[] for _ in range(n + 1)]
    
    generate("", n, 0, 0, 0, res)
    answer = []
    
    for length in range(3, n + 1):
        answer.extend(res[length])
    
    print("\n".join(answer))