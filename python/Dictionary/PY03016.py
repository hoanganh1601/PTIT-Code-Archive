import sys
input = sys.stdin.buffer.readline

def solve(n):
    stack = []
    freq = []
    ans = 0

    for _ in range(n):
        x = int(input())
        cnt = 1

        while stack and stack[-1] <= x:
            if stack[-1] == x:
                cnt += freq[-1]

            ans += freq.pop()
            stack.pop()

        if stack:
            ans += 1

        stack.append(x)
        freq.append(cnt)

    return ans


if __name__ == '__main__':
    n = int(input())
    print(solve(n))