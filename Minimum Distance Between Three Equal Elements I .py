class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        x=[]
        for i in range(0,len(nums)):
            for j in range(i+1,len(nums)):
                for k in range(j+1,len(nums)):
                    if nums[i]==nums[j]==nums[k]:
                        x.append(abs(i-j)+abs(j-k)+abs(k-i))
        if len(x)==0:
            return -1
        return min(x)
