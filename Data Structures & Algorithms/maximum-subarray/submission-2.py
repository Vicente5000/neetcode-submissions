class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        globalmax = nums[0]
        cur = 0
        curmax = nums[0]

        for n in nums:
            if(cur < 0):
                cur = n
                curmax = cur
            else:
                cur += n
                curmax = max(curmax, cur) 
            globalmax = max(globalmax, curmax)
            
        return globalmax
            