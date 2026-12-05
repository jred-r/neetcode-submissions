class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n == 1:
            return s

        pal_start = 0
        pal_length = 0
        curr_pal_length = 0

        for ptr in range(n):
            left, right = ptr, ptr
            while left >= 0 and right < n and s[left] == s[right]:
                curr_pal_length = right - left + 1
                if curr_pal_length > pal_length:
                    pal_start = left
                    pal_length = curr_pal_length
                left -= 1
                right += 1

            left, right = ptr, ptr + 1
            while left >= 0 and right < n and s[left] == s[right]:
                curr_pal_length = right - left + 1
                if curr_pal_length > pal_length:
                    pal_start = left
                    pal_length = curr_pal_length
                left -= 1
                right += 1

        return s[pal_start: pal_start + pal_length]
