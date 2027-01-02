if __name__ == '__main__':
    n = int(input())
    for _ in range(n):
        s = input()
        check = s[-3:]
        # print(check)
        if (check == '668'): 
            print("YES")
        else:
            print("NO")