import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []

        for x, y in points:
            # Use squared distance instead of Euclidean distance because sqrt() preserves ordering:
# if d1² < d2², then sqrt(d1²) < sqrt(d2²). This avoids unnecessary computation.
            squared_distance = x * x + y * y
            min_heap.append((squared_distance, [x, y]))

        heapq.heapify(min_heap)

        closest_points = []

        for _ in range(k):
            _, point = heapq.heappop(min_heap)
            closest_points.append(point)

        return closest_points