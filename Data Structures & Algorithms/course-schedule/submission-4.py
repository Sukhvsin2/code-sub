# BFS Approach

from collections import defaultdict, deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # Topological Sort
            # mark indegree 0 for all vertices
            # build adj_list and update indegree
            # Add vertices that has indegree 0 so no dependency to process first
            # traverse BFS 
            # if we have covered all courses by end of BFS return True otherwise False.

        # mark indegree 0
        indegree = [0] * numCourses

        # build adj_list and update indegree
        adj_list = defaultdict(list)
        for c, p in prerequisites:
            adj_list[p].append(c)
            indegree[c] += 1

        # add 0 indegree vertices
        q = deque()
        for i,v in enumerate(indegree):
            if v == 0: q.append(i)

        # traverse the graph with indegrees
        course_complete = 0
        while q:
            current_course = q.popleft()
            course_complete += 1    # marked course completed

            for next_course in adj_list[current_course]:
                indegree[next_course] -= 1 # processed since dep course is done.

                if indegree[next_course] == 0: # which means all dep courses are done
                    q.append(next_course) # add in queue to mark it complete

        
        return course_complete == numCourses

