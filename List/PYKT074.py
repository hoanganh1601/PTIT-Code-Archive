import sys
input = sys.stdin.readline

if __name__ == '__main__':
    test = int(input())

    for _ in range(test):
        arr = input().split()
        res = ""

        for x in arr:
            tmp = (res + " " + x).strip()

            if len(tmp) > 100:
                break

            res = tmp

        print(res)