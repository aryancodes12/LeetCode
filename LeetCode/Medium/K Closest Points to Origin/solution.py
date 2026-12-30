class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        squared = []
        for i in range(len(points)):
            square = points[i][0] ** 2 + points[i][1] ** 2
            squared.append([square, points[i]])

        squared.sort()

        result = []
        for i in range(k):
            result.append(squared[i][1])
            
        return result