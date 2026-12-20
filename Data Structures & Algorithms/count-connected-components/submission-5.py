class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # solution
            # max component's are N
            # on each connected edge i will do components--
            # return at last compoenents

        # Union-find pattern to build the graph
        # parent, rank

        parent = [v for v in range(n)]
        rank = [0] * n
        components = n

        def find(v):
            if parent[v] == v:
                return v

            parent[v] = find(parent[v]) # path compression
            return parent[v]

        
        def union(u, v):
            root_u, root_v = find(u), find(v)

            if root_u == root_v:
                return False

            if rank[root_u] < rank[root_v]:
                root_u, root_v = root_v, root_u

            parent[root_v] = root_u
            
            if rank[root_u] == rank[root_v]:
                rank[root_u] += 1

            return True

        for u, v in edges:
            if union(u,v):
                components-=1

        return components