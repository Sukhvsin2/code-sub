class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # build spanning tree and if i see any edge which creates cycle return that

        parent = {i: i for i in range(1, len(edges)+1)}
        rank = {i: 0 for i in range(1, len(edges)+1)}

    
        def find(v):
            if parent[v] == v:
                return v

            # cache parent for all child nodes
            parent[v] = find(parent[v])

            return parent[v]

        def union(u, v):
            root_u = find(u)
            root_v = find(v)

            if rank[root_u] > rank[root_v]: # U tree height is bigger so add in that
                parent[root_v] = root_u
            elif rank[root_u] < rank[root_v]: # v tree height is bigger so add in that
                parent[root_u] = root_v
            else:
                parent[root_v] = root_u
                rank[root_u] += 1


        for u, v in edges:
            if find(u) != find(v): # if not cycle, build tree
                union(u,v)
            else:
                return [u,v]
        