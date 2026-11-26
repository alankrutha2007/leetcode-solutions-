class Solution:
    def countPrefixes(self, words: list[str], s: str) -> int:
        c=0
        for word in words:
            if len(word)<=len(s):
                if s[:len(word)]==word:
                    c+=1
        return c
