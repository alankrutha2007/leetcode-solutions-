class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        alphabets="abcdefghijklmnopqrstuvwxyz"
        if set(sentence)==set(alphabets):
            return True
        return False
