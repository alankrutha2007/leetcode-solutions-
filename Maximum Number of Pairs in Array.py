class Solution:
    def numberOfPairs(self, nums: List[int]) -> List[int]:
        pairs=0
        leftover=0
        for num in set(nums):
            freq=nums.count(num)
            pairs+=freq//2
            if freq%2!=0:
                leftover+=1
        return [pairs,leftover]
