class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        ans=[]
        for i in range(len(s)):
            for j in range(len(t)):
                if s[i]==t[j]:
                    ans.append(abs(i-j))
        return sum(ans)
