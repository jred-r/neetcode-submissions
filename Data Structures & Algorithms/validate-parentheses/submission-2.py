class Solution:
    def isValid(self, s: str) -> bool:
        n = len(s)
        if n % 2 != 0:
            return False

        stack = []
        pairs = {
            "}": "{",
            ")": "(",
            "]": "[",
        }
        for ch in s:
            if not ch in pairs:
                stack.append(ch)
            elif not stack or stack.pop() != pairs[ch]:
                return False

        return not stack
