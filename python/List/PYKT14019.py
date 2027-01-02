import sys


def solve_case(n: int, t: list) -> int:
    t.sort()
    max_time = 2 * n
    inf = 10**9

    # dp[j]: tổng độ tệ nhỏ nhất cho i-1 bánh đầu dùng các phút trong 1..j
    dp = [0] * (max_time + 1)

    for i in range(1, n + 1):
        ti = t[i - 1]
        ndp = [inf] * (max_time + 1)
        for j in range(i, max_time + 1):
            take = dp[j - 1] + abs(ti - j)
            skip = ndp[j - 1]
            ndp[j] = take if take < skip else skip
        dp = ndp

    return dp[max_time]


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    tc = int(data[0])
    idx = 1
    out = []
    for _ in range(tc):
        n = int(data[idx])
        idx += 1
        t = list(map(int, data[idx : idx + n]))
        idx += n
        out.append(str(solve_case(n, t)))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()