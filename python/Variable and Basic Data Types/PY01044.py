if __name__ == '__main__':
    words1 = set(input().lower().split())
    words2 = set(input().lower().split())
    
    # print(words1)
    
    union_word = words1 | words2
    intersection_word = words1 & words2
    
    print(" ".join(sorted(union_word)))
    print(" ".join(sorted(intersection_word)))