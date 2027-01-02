class ThiSinh:
    def __init__(self, id, name, score, dan_toc, khu_vuc):
        self.id = f"TS{id:02d}"
        self.name = " ".join([w.capitalize() for w in name.strip().split()])
        
        diem_kv = 1.5 if khu_vuc == 1 else (1.0 if khu_vuc == 2 else 0.0)
        diem_dt = 0.0 if dan_toc.strip() == "Kinh" else 1.5
                
        self.tong_diem = score + diem_kv + diem_dt
        if self.tong_diem >= 20.5:
            self.status = "Do"
        else:
            self.status = "Truot"
        
    def __str__(self):
        return f"{self.id} {self.name} {self.tong_diem:.1f} {self.status}"
                             
if __name__ == '__main__':
    n = int(input())
    ds = []
    for i in range(1, n + 1):
        name = input()
        score = float(input())
        dan_toc = input()
        khu_vuc = int(input())
        
        ds.append(ThiSinh(i, name, score, dan_toc, khu_vuc))
    
    ds.sort(key = lambda x : (-x.tong_diem, x.id))
    for ts in ds:
        print(ts)
