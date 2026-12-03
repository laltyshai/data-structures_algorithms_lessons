import heapq


class Solution:


  def _manhattan(self, p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

  def minCostConnectPoints(self, points):
    n = len(points)
    visited = set()
    min_heap = [(0, 0)]  # (cost, point_index)
    total_cost = 0

    while len(visited) < n:
      cost, i = heapq.heappop(min_heap)

      if i in visited:
        continue

      visited.add(i)
      total_cost += cost

      for j in range(n):
        if j not in visited:
          dist = self._manhattan(points[i], points[j])
          heapq.heappush(min_heap, (dist, j))

    return total_cost