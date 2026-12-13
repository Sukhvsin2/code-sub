# DFS Solution
from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        # mark all vertices white
        visited = ["white"] * numCourses

        # build adj_list
        adj_list = defaultdict(list)

        for c, p in prerequisites:
            adj_list[p].append(c)

        result = []

        def dfs_helper(u):
            
            # if we are processing, means it's a cycle
            if visited[u] == "grey": return False

            # already processed, so prereq is done.
            if visited[u] == "black": return True

            # mark it processing
            visited[u] = "grey"

            for v in adj_list[u]: # process neighbors
                if not dfs_helper(v): return False
                

            # once all neighbors processed
            # mark visited
            visited[u] = "black"
            result.append(u)

            return True

        for i, v in enumerate(visited):
            # if not processed
            if v == "white":
                # if we have cycle
                if not dfs_helper(i): 
                    return []

        return result[::-1]