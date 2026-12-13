# DFS solution
from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        
        # set degree 0
        visited = ["white"] * numCourses

        # build adjList and update degree
        adj_list = defaultdict(list)
        for c, p in prerequisites:
            adj_list[p].append(c)

        def dfs_helper(u):

            if visited[u] == "grey":
                return False

            if visited[u] == "black":
                return True

            visited[u] = "grey"
            for v in adj_list[u]:
                if not dfs_helper(v): return False
                    

            visited[u] = "black"

            return True


        for i, v in enumerate(visited):
            # if not processed
            if v == "white":
                if not dfs_helper(i):
                    return False

        return True
        
