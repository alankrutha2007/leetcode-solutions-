class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        prev=0
        for ch in s.split():
            if ch.isdigit():
                num=int(ch)
                if num<=prev:
                    return False
                prev=num
        return True
