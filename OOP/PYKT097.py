import sys

def chuanHoa(s):
    return " ".join(s.strip().split()).capitalize()

if __name__ == "__main__":
    for line in sys.stdin:
        tmp = ""
        for x in line:
            if x in '.!?':
                print(chuanHoa(tmp) + x)
                tmp = ""
            else:
                tmp += x
        
        # xau cuoi
        if tmp.strip():
            print(chuanHoa(tmp) + '.')
                