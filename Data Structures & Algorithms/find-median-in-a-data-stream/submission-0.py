import heapq


class MedianFinder:
    def __init__(self):
        self.lower_half = []  # max heap (stored as negatives)
        self.upper_half = []  # min heap

    def addNum(self, num: int) -> None:
        if self.upper_half and num > self.upper_half[0]:
            heapq.heappush(self.upper_half, num)
        else:
            heapq.heappush(self.lower_half, -num)

        if len(self.lower_half) > len(self.upper_half) + 1:
            value = -heapq.heappop(self.lower_half)
            heapq.heappush(self.upper_half, value)

        elif len(self.upper_half) > len(self.lower_half) + 1:
            value = heapq.heappop(self.upper_half)
            heapq.heappush(self.lower_half, -value)

    def findMedian(self) -> float:
        if len(self.lower_half) > len(self.upper_half):
            return -self.lower_half[0]

        if len(self.upper_half) > len(self.lower_half):
            return self.upper_half[0]

        return (-self.lower_half[0] + self.upper_half[0]) / 2
