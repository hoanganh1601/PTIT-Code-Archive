if __name__ == '__main__':
    n = int(input())
    res = []
    segments = []
    
    for _ in range(n):
        toa_do = list(map(int, input().split()))
        x1, y1, x2, y2, x3, y3 = toa_do
        t = [(x1, y1), (x2, y2), (x3, y3)]
        min_x = min(x1, x2, x3)
        max_x = max(x1, x2, x3)
        
        edge = []
        for i in range(3):
            p1, p2 = t[i], t[(i + 1) % 3]
            segments.append((p1, p2))
            
            if p1[0] > p2[0]:
                p1, p2 = p2, p1
            
            if p1[0] != p2[0]:
                tmp = (p2[1] - p1[1]) / (p2[0] - p1[0])
                edge.append((p1[0], p2[0], p1[1], tmp))
        
        res.append((min_x, max_x, edge))
    
    x = []
    n_seg = len(segments)
    
    for seg in segments:
        x.append(seg[0][0])
        x.append(seg[1][0])
            
    for i in range(n_seg):
        for j in range(i + 1, n_seg):
            p1, p2 = segments[i]
            p3, p4 = segments[j]
            
            dx1, dy1 = p2[0] - p1[0], p2[1] - p1[1]
            dx2, dy2 = p4[0] - p3[0], p4[1] - p3[1]
            
            det = dx1 * dy2 - dy1 * dx2
            
            if det != 0:
                num_t1 = (p3[0] - p1[0]) * dy2 - (p3[1] - p1[1]) * dx2
                num_t2 = (p3[0] - p1[0]) * dy1 - (p3[1] - p1[1]) * dx1
                
                t1 = num_t1 / det
                t2 = num_t2 / det
                
                if 0 <= t1 <= 1 and 0 <= t2 <= 1:
                    x.append(p1[0] + t1 * dx1)
    
    x.sort()
    unique_x = []
    for cur_x in x:
        if not unique_x or cur_x - unique_x[-1] > 1e-9:
            unique_x.append(cur_x)
            
    total_area = 0.0
    for i in range(len(unique_x) - 1):
        w = unique_x[i + 1] - unique_x[i]
        if w < 1e-9:
            continue
        
        mid = (unique_x[i] + unique_x[i + 1]) / 2.0
        intervals = []
        
        for min_x, max_x, t_edges in res:
            if min_x <= mid <= max_x:
                y_min = float("inf")
                y_max = float("-inf")
                
                for e in t_edges:
                    if e[0] <= mid <= e[1]:
                        y = e[2] + e[3] *(mid - e[0])
                        if y < y_min:
                            y_min = y
                        if y > y_max:
                            y_max = y
                if y_min <= y_max:
                    intervals.append([y_min, y_max])
    
        if not intervals:
            continue
        
        intervals.sort(key = lambda item : item[0])
        merged = 0.0
        cur_min, cur_max = intervals[0]
        
        for it in intervals[1:]:
            if it[0] <= cur_max:
                if it[1] > cur_max:
                    cur_max = it[1]
        
            else:
                merged += cur_max - cur_min
                cur_min, cur_max = it
        
        merged += cur_max - cur_min
        
        total_area += merged * w
    print(f"{total_area:.6f}")