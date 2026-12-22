class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        c=float('inf')
        for i in range(1,len(nums)):
            for j in range(i+1,len(nums)):
                cost=nums[0]+nums[i]+nums[j]
                c=min(c,cost)
        return c
