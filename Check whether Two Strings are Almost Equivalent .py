class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        for ch in "abcdefghijklmnopqrstuvwxyz":
            c1=word1.count(ch)
            c2=word2.count(ch)
            if abs(c1-c2)>3:
                return False
        return True
