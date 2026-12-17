class ThiSinh:
    def __init__(self, name, dob, mon1, mon2, mon3):
        self.name = name
        self.dob = dob
        self.mon1 = mon1
        self.mon2 = mon2
        self.mon3 = mon3
        
    def tongDiem(self):
        return self.mon1 + self.mon2 + self.mon3
    
    def __str__(self):
        return f"{self.name} {self.dob} {self.tongDiem():.1f}"

if __name__ == "__main__":
    name = input()
    dob = input()
    mon1 = float(input())
    mon2 = float(input())
    mon3 = float(input())
    
    print(ThiSinh(name, dob, mon1, mon2, mon3))