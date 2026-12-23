class Solution:
    def countAsterisks(self, s: str) -> int:
        c=0
        bars=0
        for i in range(len(s)):
            if s[i]=="|":
                bars+=1
            elif s[i]=="*" and bars%2==0:
                c+=1
        return c
