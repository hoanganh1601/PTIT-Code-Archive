if __name__ == '__main__':
    test = int(input())
    for _ in range(test):
        n = int(input())
        arr = list(map(int, input().split()))
        
        res = []
        st = []
        
        for i in range(n):
            while st and arr[st[-1]] <= arr[i]:
                st.pop()
            
            if not st:
                res.append(i + 1)
            else:
                res.append(i - st[-1])
            
            st.append(i)
        
        print(*res)