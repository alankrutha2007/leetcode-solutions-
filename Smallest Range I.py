class Solution:
    def smallestRangeI(self, nums: List[int], k: int) -> int:
        min_num=min(nums)
        max_num=max(nums)
        ans=(max_num-k)-(min_num+k)
        if ans<0:
            return 0
        return ans
