class Solution:
    def makeFancyString(self, s: str) -> str:
        ans=""
        for i in range(len(s)):
            if len(ans)<2 or s[i]!=ans[-1] or s[i]!=ans[-2]:
                ans+=s[i]
        return ans
