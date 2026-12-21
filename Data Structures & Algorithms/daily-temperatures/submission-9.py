class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        days = [0] * n
        stack = []
        for index, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                stored_temp, stored_index = stack.pop()
                days[stored_index] = index - stored_index
            stack.append((temp, index))
        return days
