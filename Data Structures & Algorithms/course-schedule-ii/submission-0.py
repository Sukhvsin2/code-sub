from collections import deque, defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        # set indegree 0
        indegree = [0] * numCourses

        # build adj list and update indegrees
        adj_list = defaultdict(list)
        for c, p in prerequisites:
            adj_list[p].append(c)
            indegree[c] += 1

        q = deque()

        # add courses with degree 0
        for i, v in enumerate(indegree):
            if v == 0: q.append(i)
        
        result = [] # save order

        while q:
            curr_c = q.popleft()

            result.append(curr_c) # visited

            # process curr_c neighbors
            for future_c in adj_list[curr_c]:
                indegree[future_c] -= 1
                
                # add course for processing if all prereqs are processed
                if indegree[future_c] == 0:
                    q.append(future_c)
        
        if len(result) != numCourses: return []

        return result