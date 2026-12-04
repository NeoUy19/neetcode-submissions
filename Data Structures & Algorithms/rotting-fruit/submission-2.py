class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0 
        queue = deque()
        for row in range(len(grid)): #scan the grid counting fresh and adding rotten to the q
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    fresh += 1
                if grid[row][col] == 2:
                    queue.append((row,col))
        minute = 0
        while queue and fresh > 0:
            for _ in range(len(queue)):
                row, col = queue.popleft()
                if row + 1 < len(grid) and grid[row+1][col] == 1: #down
                    grid[row+1][col] = 2
                    queue.append((row+1, col))
                    fresh -= 1
                if row - 1 >= 0 and grid[row-1][col] == 1: #up
                    grid[row-1][col] = 2
                    queue.append((row-1, col))
                    fresh -= 1
                if col + 1 < len(grid[0]) and grid[row][col+1] == 1: #right
                    grid[row][col+1] = 2
                    queue.append((row, col+1))
                    fresh -= 1
                if col - 1 >= 0 and grid[row][col-1] == 1: #left
                    grid[row][col-1] = 2
                    queue.append((row, col-1))
                    fresh -= 1
            minute += 1
        if fresh == 0:
            return minute
        else:
            return -1


