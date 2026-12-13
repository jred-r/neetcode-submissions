class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}
        n = len(text1)
        m = len(text2)
        
        def build(idx1, idx2):
            if (idx1, idx2) in memo:
                return memo[(idx1, idx2)]
            
            if idx1 == n or idx2 == m:
                return 0

            result = 0
            if text1[idx1] == text2[idx2]:                
                result = 1 + build(idx1+1, idx2+1)
            else:
                result  = max(build(idx1+1, idx2), build(idx1, idx2+1))

            memo[idx1, idx2] = result
            return result
            
        return build(0,0)
            
            
        