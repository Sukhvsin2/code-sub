from collections import deque, defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if not prerequisites: return True
        
        # set degree to 0
        degree = [0] * numCourses
        
        # build adj list
        adj_list = defaultdict(list)

        # build indegrees
        for c,p in prerequisites:
            adj_list[p].append(c)
            degree[c]+=1
        
        q = deque()
        result = 0
        
        for p,v in enumerate(degree):
            if v == 0:
                q.append(p)

        while q:
            pre_course = q.popleft()
            result+=1 # visited
            
            for future_course in adj_list[pre_course]:
                degree[future_course]-=1
                if degree[future_course] == 0:
                    q.append(future_course)

        if result != numCourses: return False
        # default 
        return True