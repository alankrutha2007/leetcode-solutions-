class Solution:
    def shortestToChar(self, s: str, c: str) -> list[int]:
        answer=[]
        for i in range(len(s)):
            mini = float('inf')
            for j in range(len(s)):
                if s[j] == c:
                    d = abs(i - j)
                    if d < mini:
                        mini = d
            answer.append(mini)
        return answer
