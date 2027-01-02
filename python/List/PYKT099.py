if __name__ == '__main__':
    with open('DATA1.in', 'r') as f:
        a = set(f.read().lower().split())

    with open('DATA2.in', 'r') as f:
        b = set(f.read().lower().split())

    print(*sorted(a - b))
    print(*sorted(b - a))