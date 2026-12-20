class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        # Algo
            # build Adj_list
            # do dijsktra - calculate all dist from k and return max of dist

        q = []
        dist = [float('inf')] * (n+1)

        adj_list = defaultdict(list)
        for u, v, w in times:
            adj_list[u].append((w, v))

        dist[k] = 0 # self dist 0

        heapq.heappush(q, (0, k))

        while q:
            dis, node = heapq.heappop(q)
            if dis > dist[node]: continue
            # explore neighbors
            for d, n in adj_list[node]:
                if d + dis < dist[n]:
                    dist[n] = d+dis
                    heapq.heappush(q, (dist[n], n))

        return -1 if max(dist[1:]) == float('inf') else max(dist[1:])
