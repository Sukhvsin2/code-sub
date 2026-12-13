# BFS
from collections import deque, defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        visiting_order = []
        
        parent = [v for v in range(numCourses)]
        indegree = [0] * numCourses

        # build adj_list
        adj_list = defaultdict(list)
        for c, p in prerequisites:
            adj_list[p].append(c)
            indegree[c] += 1

        q = deque()

        # add no dep courses in queue
        for i, v in enumerate(indegree):
            if v == 0:
                q.append(i)

        # process queue
        while q:
            current_course = q.popleft()
            visiting_order.append(current_course) # processed

            # processing next courses
            for future_course in adj_list[current_course]:
                indegree[future_course] -= 1 # 1 prev dep cleared for this course

                if indegree[future_course] == 0: # check if all prev dep are cleared?
                    q.append(future_course) # add in queue to process

        return [] if len(visiting_order) != numCourses else visiting_order