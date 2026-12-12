class KthLargest:

    k = 0
    nums = []

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums
        heapq.heapify_max(self.nums)


    def add(self, val: int) -> int:
        heapq.heappush_max(self.nums, val)
        poppers = []
        for i in range(self.k):
            poppers.append(heapq.heappop_max(self.nums))
        res = poppers[-1]
        for e in poppers:
            heapq.heappush_max(self.nums, e)
        return res
