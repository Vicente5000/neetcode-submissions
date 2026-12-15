class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        m = {}
        res = 0
        for n in nums:
            if n in m:
                continue
            temp = 0
            if n-1 in m:
                temp = m[n-1]
            m[n] = temp + 1
            nextNum = n+1
            
            while nextNum in m:
                m[nextNum] = m[nextNum-1] + 1
                nextNum += 1

            res = max(res, m[nextNum-1])
        return res
