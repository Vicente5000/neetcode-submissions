class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for i, point  in enumerate(points):
            heapq.heappush(heap,(math.sqrt( (point[0]*point[0]) + (point[1]*point[1]) ), i))
        
        res = []
        while k > 0:
            res.append(points[ heapq.heappop(heap)[1] ])
            k -= 1
        
        return res