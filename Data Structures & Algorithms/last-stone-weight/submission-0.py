class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        pq = stones
        heapq.heapify_max(pq)
        while len(pq) > 1:
            s1 = heapq.heappop_max(pq)
            s2 = heapq.heappop_max(pq)
            s3 = self.simulateRound(s1, s2)
            if s3 != 0:
                heapq.heappush_max(pq, s3)
        if len(pq) == 1:
            return heapq.heappop_max(pq)
        return 0


    def simulateRound(self, s1: int, s2: int) -> int:
        return s1 - s2