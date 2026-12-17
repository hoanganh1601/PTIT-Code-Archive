import sys
input = sys.stdin.readline

class Truong:
    def __init__(self, stt, ma, ten):
        self.stt = f"Team{stt:02d}"
        self.ma = ma
        self.ten = ten
    
    def __str__(self):
        return f"{self.ma} {self.ten}"
        
class ThiSinh:
    def __init__(self, stt, ten, maTeam):
        self.stt = f"C{stt:03d}"
        self.ten = ten
        self.maTeam = maTeam
    
    def __str__(self):
        return f"{self.stt} {self.ten} {self.maTeam}"

if __name__ == '__main__':
    n = int(input().strip())
    dsTeam = {}
    for i in range(n):
        ma = input().strip()
        ten = input().strip()
        
        team = Truong(i + 1, ma, ten)
        dsTeam[team.stt] = team
    
    ds = []
    m = int(input().strip())
    for i in range(m):
        ten = input().strip()
        maTeam = input().strip()
        
        ds.append(ThiSinh(i + 1, ten, dsTeam[maTeam]))
    
    ds.sort(key = lambda x : (x.ten))
    for ts in ds:
        print(ts)