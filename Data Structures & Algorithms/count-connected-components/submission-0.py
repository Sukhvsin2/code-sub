class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # find components by nodes and edges
        #1 init parent, rank
        #2 track root's rank while processing edges
        #3 return root's rank

        parent = list(range(n))
        # rank = [0] * n
        size = [1] * n
        components = n

        def find(v):
            if parent[v] == v:
                return v

            parent[v] = find(parent[v])
            
            return parent[v]

        def union(u, v):
            nonlocal components
            root_u, root_v = find(u), find(v)

            if root_u == root_v: 
                return

            components -= 1
            if size[root_u] < size[root_v]:
                # swap
                root_u, root_v = root_v, root_u

            parent[root_v] = root_u
            size[root_u] += 1


        for u,v in edges:
            union(u,v)

        return components