def HanoiTower(n, start, mid, end):
    if n == 1:
        print(start + " -> " + end)
        return
    # Chuyen n - 1 tu start -> mid
    HanoiTower(n - 1, start, end, mid)

    # Chuyen 1 chiec tu start -> end
    print(start + " -> " + end)
    
    # Chuyen n - 1 tu mid -> end
    HanoiTower(n - 1, mid, start, end)
    
if __name__ == '__main__':
    n = int(input())
    HanoiTower(n, "A", "B", "C")