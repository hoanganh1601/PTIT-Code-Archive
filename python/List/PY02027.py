if __name__ == '__main__':
    test = int(input())
    res = []
    for _ in range(test):
        s = input() + 'a'
        tmp = ""
        for x in s:
            if x.isdigit():
                tmp += x
            elif tmp:
                res.append(int(tmp))
                tmp = ""
    
    res.sort()
    print(*res, sep = "\n")