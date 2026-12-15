class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        def hash(text:str) -> [int]:
            freq = [0] * 26
            for ch in text:
                freq[ord(ch) - ord('a')] += 1
            return freq

        return hash(s) == hash(t)
        
        

        