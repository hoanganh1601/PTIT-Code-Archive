if __name__ == '__main__':
    
    test = int(input())
    for _ in range(test):
        num = input()
        numReversed = num[::-1]
        check = True

        for i in range(1, len(num)):
            if abs(ord(num[i]) - ord(num[i - 1])) != abs(ord(numReversed[i]) - ord(numReversed[i - 1])):
                check = False
                break
        
        print("YES" if check else "NO")
         
