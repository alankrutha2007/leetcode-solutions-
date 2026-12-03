class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        ans=[]
        for i in range(len(s)-2):
            substring=s[i:i+3]
            if len(set(substring))==3:
                ans.append(substring)
        return len(ans)
