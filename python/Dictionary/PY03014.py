import sys
input = sys.stdin.readline

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        s = input().strip()
        stack = []
        ans = []
        cnt = 0

        for c in s:
            if c == '(':
                cnt += 1
                stack.append(str(cnt))
                ans.append(stack[-1])

            elif c == ')':
                ans.append(stack.pop())

        print(' '.join(ans))