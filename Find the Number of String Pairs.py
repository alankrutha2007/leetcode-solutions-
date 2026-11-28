class Solution:
    def maximumNumberOfStringPairs(self, words: List[str]) -> int:
        s=set(words)
        count=0
        for i in words:
            reverse=i[::-1]
            if reverse in s and reverse!=i:
                count+=1
                s.remove(i)
                s.remove(reverse)
        return count
