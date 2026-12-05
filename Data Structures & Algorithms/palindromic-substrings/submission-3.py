class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        n = len(s)
        if n == 1:
            return 1
        
        for ptr in range(n):
            left, right = ptr, ptr
            while left >= 0 and right < n and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1
            
            left, right = ptr, ptr + 1
            while left >= 0 and right < n and s[left] == s[right]:
                count +=1
                left -= 1
                right += 1
            
        return count
        