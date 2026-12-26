class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans=[]
        for bulb in bulbs:
            if bulbs.count(bulb)%2!=0 and bulb not in ans :
                ans.append(bulb)
        return sorted(ans)
