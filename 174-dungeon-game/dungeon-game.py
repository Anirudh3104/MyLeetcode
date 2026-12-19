class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        # def dungeonpaths(i,j):
        #     if i>n-1 or j>m-1:
        #         return float("inf")
        #     if i==n-1 and j==m-1:
        #         memo[i][j]= max(1,1-dungeon[i][j])
        #         return memo[i][j]
        #     if memo[i][j]!=-1:
        #         return memo[i][j]
        #     right=dungeonpaths(i,j+1)
        #     down=dungeonpaths(i+1,j)
        #     x=min(right,down)-dungeon[i][j]
        #     memo[i][j]=max(1,x)
        #     return memo[i][j]
        # n,m=len(dungeon),len(dungeon[0])
        # memo = [[-1]*m for _ in range(n)]
        # return dungeonpaths(0,0)
        n,m = len(dungeon),len(dungeon[0])
        dp=[[-1]*m for _ in range(n)]
        for i in range(n-1,-1,-1):
            for j in range(m-1,-1,-1):
                if i==n-1 and j==m-1:
                    dp[i][j]= max(1,1-dungeon[i][j])
                else:
                    right,down=float("inf"),float("inf")
                    if (j+1)<m:
                        right = dp[i][j+1]
                    if (i+1)<n:
                        down=dp[i+1][j]
                    x=min(right,down)-dungeon[i][j]
                    dp[i][j]=max(1,x)
        return dp[0][0]