def Find(parent, u):
    if parent[u] == u: return u
    parent[u] = Find(parent, parent[u])
    return parent[u]

if __name__ == '__main__':
    q = int(input())
    parent = [i for i in range(100005)]
    
    for _ in range(q):
        x, y, z = map(int, input().split())
        if z == 1:
            root_x = Find(parent, x)
            root_y = Find(parent, y)
            if root_x != root_y:
                parent[root_x] = root_y
        else:
            if Find(parent, x) == Find(parent, y):
                print(1)
            else:
                print(0)