class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adj=[[]for _ in range(numCourses)]
        for _ in range(len(prerequisites)):
            v,u=prerequisites[_]
            adj[u].append(v)
        indegree =[0]*numCourses
        for i in range(len(adj)):
            for j in range(len(adj[i])):
                indegree[adj[i][j]]+=1
        queue = deque([])
        ans=[]
        for i in range(len(indegree)):
            if not indegree[i]:
                queue.append(i)
                ans.append(i)
        while queue:
            node = queue.popleft()
            for neighbour in adj[node]:
                indegree[neighbour]-=1
                if indegree[neighbour] ==0:
                    queue.append(neighbour)
                    ans.append(neighbour)
        return len(ans) == numCourses
                




        