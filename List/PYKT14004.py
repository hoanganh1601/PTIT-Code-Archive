import sys


def main():
    a = list(map(int, sys.stdin.read().split()))
    if len(a) < 12:
        return
    a = a[:12]

    total = sum(a)
    min_possible = 0 if total % 4 == 0 else 1
    ans = float("inf")

    for i1 in range(1, 11):
        for j1 in range(i1 + 1, 12):
            s1 = a[0] + a[i1] + a[j1]
            rem1 = [a[k] for k in range(1, 12) if k != i1 and k != j1]

            for i2 in range(1, 8):
                for j2 in range(i2 + 1, 9):
                    s2 = rem1[0] + rem1[i2] + rem1[j2]
                    cmin2 = s1 if s1 < s2 else s2
                    cmax2 = s2 if s1 < s2 else s1
                    if cmax2 - cmin2 >= ans:
                        continue

                    rem2 = [rem1[k] for k in range(1, 9) if k != i2 and k != j2]
                    sum_rem2 = total - s1 - s2

                    for i3 in range(1, 5):
                        for j3 in range(i3 + 1, 6):
                            s3 = rem2[0] + rem2[i3] + rem2[j3]
                            s4 = sum_rem2 - s3

                            cmin = cmin2
                            cmax = cmax2
                            if s3 < cmin:
                                cmin = s3
                            elif s3 > cmax:
                                cmax = s3
                            if s4 < cmin:
                                cmin = s4
                            elif s4 > cmax:
                                cmax = s4

                            diff = cmax - cmin
                            if diff < ans:
                                ans = diff
                                if ans == min_possible:
                                    sys.stdout.write(f"{ans}\n")
                                    return

    sys.stdout.write(f"{ans}\n")


if __name__ == "__main__":
    main()