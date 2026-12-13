# DFS 
from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        visited = ["white"] * numCourses

        adj_list = defaultdict(list)

        for c, p in prerequisites:
            adj_list[p].append(c)

        visited_order = []

        def dfs_helper(u):
            
            if visited[u] == "grey":
                return False # cycle

            if visited[u] == "black":
                return True # visited

            # mark it processing
            visited[u] = "grey"

            # process future courses
            for v in adj_list[u]:
                if not dfs_helper(v):
                    return False

            # mark it visited
            visited[u] = "black"
            visited_order.append(u)

            return True

        for i, v in enumerate(visited):
            if v == "white":
                if not dfs_helper(i):
                    return []

        return visited_order[::-1]