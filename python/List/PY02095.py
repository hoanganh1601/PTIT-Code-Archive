from collections import deque

def bfs(start, target):
    adj = [[] for _ in range(16)]

    for i in range(16):
        if i >= 4:
            adj[i].append(i - 4)  # Lên
        if i < 12:
            adj[i].append(i + 4)  # Xuống
        if i % 4 > 0:
            adj[i].append(i - 1)  # Trái
        if i % 4 < 3:
            adj[i].append(i + 1)  # Phải

    q = deque([start])
    parent = {start: None}

    while q:
        s = q.popleft()

        if s == target:
            break

        a = list(s)

        for i in range(16):
            if s[i] == '0':
                continue

            for j in adj[i]:
                if s[j] == '1':
                    continue

                a[i], a[j] = '0', '1'
                t = ''.join(a)

                a[i], a[j] = '1', '0'

                if t not in parent:
                    parent[t] = (s, i, j)
                    q.append(t)

    # Truy vết đường đi
    ans = []
    s = target

    while s != start:
        s, i, j = parent[s]

        ans.append((i // 4 + 1, i % 4 + 1,
                    j // 4 + 1, j % 4 + 1))

    ans.reverse()
    return ans

if __name__ == '__main__':
    start = ''.join(input().strip() for _ in range(4))
    target = ''.join(input().strip() for _ in range(4))

    ans = bfs(start, target)

    print(len(ans))
    for move in ans:
        print(*move)