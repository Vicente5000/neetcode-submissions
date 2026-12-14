class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        globalmax = nums[0]
        cur = 0

        for n in nums:
            if(cur < 0):
                cur = n
            else:
                cur += n
            globalmax = max(globalmax, cur)
            
        return globalmax
            