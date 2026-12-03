class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0 
        q = deque()
        for row in range(len(grid)): #go through the grid counting fresh and adding rotten to the queue
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    fresh +=1
                if grid[row][col] == 2:
                    q.append((row,col))
        minutes = 0
        while q and fresh > 0:
            for level in range(len(q)):
                row, col =q.popleft()
                print (row,col)
                print (minutes)
                if col-1 >=0 and grid[row][col - 1] == 1: #left
                    grid[row][col-1] = 2
                    fresh -= 1
                    q.append((row,col-1))
                if  col+1 < len(grid[0]) and grid[row][col + 1] == 1: #right
                    grid[row][col+1] = 2
                    fresh -= 1
                    q.append((row,col+1))
                if row+1 < len(grid)  and grid[row+1][col] == 1: #down
                    grid[row+1][col] = 2
                    fresh -= 1
                    q.append((row+1,col))
                if row-1 >= 0 and grid[row-1][col] == 1: #up
                    grid[row-1][col] = 2
                    fresh -= 1
                    q.append((row-1,col))  
            minutes += 1
          
        if fresh == 0:
            return minutes
        else:
            return -1
            