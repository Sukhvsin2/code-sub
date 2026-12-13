from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        if not prerequisites: return True

        
        # set degree to 0
        degree = {v:0 for v in range(numCourses)}
        
        # build adj list
        adj_list = defaultdict(list)
        for c, p in prerequisites:
            adj_list[p].append(c)

        # build dep graph
        for p in adj_list:
            for c in adj_list[p]:
                degree[c]+=1

        
        q = deque()
        result = set()
        
        for p,v in degree.items():
            if v == 0:
                q.append(p)

        while q:
            pre_course = q.popleft()
            result.add(pre_course) # visited
            
            for future_course in adj_list[pre_course]:
                

                degree[future_course]-=1
                if degree[future_course] == 0:
                    q.append(future_course)

        if len(result) != numCourses: return False
        # default 
        return True