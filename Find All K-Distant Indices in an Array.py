class Solution:
    def findKDistantIndices(self, nums: list[int], key: int, k: int) -> list[int]:
        ans=[]
        for i in range(0,len(nums)):
            for j in range(0,len(nums)):
                if nums[j]==key and abs(i-j)<=k:
                    ans.append(i)
                    break
        return ans
