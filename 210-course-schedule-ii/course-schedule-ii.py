class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        if not prerequisites:
            return [i for i in range(numCourses)]
        adj =[[]for _ in range(numCourses)]
        for i in range(len(prerequisites)):
            v,u = prerequisites[i]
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
                if indegree[neighbour]==0:
                    queue.append(neighbour)
                    ans.append(neighbour)
        return ans if len(ans)== numCourses else []
        