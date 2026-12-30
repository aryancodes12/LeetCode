class Solution:
    def minAreaFreeRect(self, points: list[list[int]]) -> float:
        n = len(points)
        groups = defaultdict(list)

        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                
                center = (x1 + x2, y1 + y2)
                dist_sq = (x2 - x1) ** 2 + (y2 - y1) ** 2
                
                groups[(center, dist_sq)].append((i, j))

        min_area = float('inf')

        for pairs in groups.values():
            m = len(pairs)
            for a in range(m):
                p1, p2 = pairs[a]
                for b in range(a + 1, m):
                    p3, p4 = pairs[b]
                    
                    x1, y1 = points[p1]
                    x3, y3 = points[p3]
                    x4, y4 = points[p4]
                    
                    side1 = math.dist((x1, y1), (x3, y3))
                    side2 = math.dist((x1, y1), (x4, y4))
                    
                    min_area = min(min_area, side1 * side2)

        return 0.0 if min_area == float('inf') else min_area
        