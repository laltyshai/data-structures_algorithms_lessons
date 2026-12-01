from collections import defaultdict
import heapq

def delay(times, n,k):
    t = {}
    adj=defaultdict(list)
    q=[(0,k)]
    for source, destination, weight in times:
        adj[source].append((destination, weight))
    while q:
        time,node, = heapq.heappop(q)
        if node not in t:
            t[node] = time
            for destination, weight in adj[node]:
                heapq.heappush(q, (time+weight , destination))
    return max(t.values()) if len(t)==n else -1


import unittest


class TestDelay(unittest.TestCase):
    # examples from the problem
    def test_example_1(self):
        self.assertEqual(delay([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2)

    def test_example_2(self):
        self.assertEqual(delay([[1, 2, 1]], 2, 1), 1)

    def test_example_3_unreachable(self):
        self.assertEqual(delay([[1, 2, 1]], 2, 2), -1)

    # edge cases
    def test_single_node_no_edges(self):
        self.assertEqual(delay([], 1, 1), 0)

    def test_zero_weight_edge(self):
        self.assertEqual(delay([[1, 2, 0]], 2, 1), 0)

    def test_edges_are_one_way(self):
        self.assertEqual(delay([[2, 1, 1]], 2, 1), -1)

    def test_node_with_no_edges_at_all(self):
        self.assertEqual(delay([[1, 2, 1], [2, 3, 1]], 4, 1), -1)

    # correctness of shortest paths
    def test_longer_path_is_faster(self):
        # 1->3->2 costs 2, direct 1->2 costs 10
        self.assertEqual(delay([[1, 2, 10], [1, 3, 1], [3, 2, 1]], 3, 1), 2)

    def test_answer_is_max_not_sum(self):
        self.assertEqual(delay([[1, 2, 5], [1, 3, 3]], 3, 1), 5)

    def test_cycle(self):
        self.assertEqual(delay([[1, 2, 1], [2, 1, 1], [2, 3, 2]], 3, 1), 3)

    def test_parallel_edges_pick_cheapest(self):
        self.assertEqual(delay([[1, 2, 7], [1, 2, 3]], 2, 1), 3)

    def test_bigger_graph(self):
        times = [[1, 2, 2], [1, 3, 5], [2, 3, 1], [2, 4, 7], [3, 4, 2], [4, 5, 1]]
        # 1->2 (2), ->3 (3), ->4 (5), ->5 (6)
        self.assertEqual(delay(times, 5, 1), 6)


if __name__ == "__main__":
    unittest.main()