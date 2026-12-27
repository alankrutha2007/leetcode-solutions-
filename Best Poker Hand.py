class Solution:
    def bestHand(self, ranks: list[int], suits: list[str]) -> str:
        if suits.count(suits[0])==5:
            return "Flush"
        for i in range(len(ranks)):
            if ranks.count(ranks[i])>=3:
                return "Three of a Kind"
        for i in range(len(ranks)):
            if ranks.count(ranks[i])>=2:
                return "Pair"
        return "High Card"
