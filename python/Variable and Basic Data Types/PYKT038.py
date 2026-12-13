s = input()
s = '0' * (((3 - len(s)) % 3) % 3) + s

res = []
for i in range(0, len(s), 3):
    x = int(s[i]) * 4 + int(s[i + 1]) * 2 + int(s[i + 2])
    res.append(str(x))

if not res:
    print("0")
else:
    print("".join(res).lstrip('0'))