class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        c=0
        for word in text.split():
            for ch in word:
                if ch in brokenLetters:
                    break
            else:
                c+=1
        return c
