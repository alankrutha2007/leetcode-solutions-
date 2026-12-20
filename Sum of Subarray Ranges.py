class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans=0
        for i in range(0,len(nums)):
            largest=nums[i]
            smallest=nums[i]
            for j in range(i,len(nums)):
                if nums[j]>largest:
                    largest=nums[j]
                if nums[j]<smallest:
                    smallest=nums[j]
                ans+=(largest-smallest)
        return ans
