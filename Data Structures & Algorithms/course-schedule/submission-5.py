# DFS Approach
from collections import defaultdict

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # Topolocial Sort - DFS (white, grey, black)
            # mark every vertext white - not visited
            # build adj list with prereqs list
            # build dfs_helper
                # 1. check if grey, means if we have cycle that dep can't be fullfiled return False.
                # 2. if it's black do nothing.
                # 3. otherwise mark it "grey", traverse adj_list and call dfs_helper in recursion.
                # 4. mark it black once all adjs are cleared.
            # start processing if the vertex is white so not visited


        # not visited
        visited = ["white"] * numCourses

        # build adj_list
        adj_list = defaultdict(list)
        for c, p in prerequisites:
            adj_list[p].append(c)
        
        def dfs_helper(u):
            if visited[u] == "grey": # we have cycle
                return False

            if visited[u] == "black": # already visited
                return True

            # processing first time
            visited[u] = "grey" # mark processing
            for v in adj_list[u]:
                if not dfs_helper(v):
                    return False
            
            visited[u] = "black"

            return True

        # process vertices
        for i,v in enumerate(visited):
            if v == "white":
                if not dfs_helper(i):
                    return False

        return True