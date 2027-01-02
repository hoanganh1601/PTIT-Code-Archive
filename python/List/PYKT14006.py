import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    m = int(data[1])
    a = list(map(int, data[2 : 2 + n]))

    # Định dạng sẵn các số: số âm được bọc trong dấu ngoặc ()
    nums = [f"({x})" if x < 0 else str(x) for x in a]
    ops = [""] * (n - 1)
    ans = []

    def dfs(idx: int, acc: int, last: int):
        if idx == n:
            if acc + last == m:
                parts = [nums[0]]
                for i in range(n - 1):
                    parts.append(ops[i])
                    parts.append(nums[i + 1])
                parts.append(f"={m}")
                ans.append("".join(parts))
            return

        x = a[idx]
        nxt_acc = acc + last

        ops[idx - 1] = "+"
        dfs(idx + 1, nxt_acc, x)

        ops[idx - 1] = "-"
        dfs(idx + 1, nxt_acc, -x)

        ops[idx - 1] = "*"
        dfs(idx + 1, acc, last * x)

    dfs(1, 0, a[0])

    if ans:
        sys.stdout.write("\n".join(ans) + "\n")
    else:
        sys.stdout.write("IMPOSSIBLE\n")


if __name__ == "__main__":
    main()