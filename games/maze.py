"""
Author: Zineb Aourid
maze problem, goal: reach G or pos wanted in 5x5 env or any env(5x5 for now)
this is a goal-based agent for now, will implement utility-based agent later(finding shortest path)
X are Walls 
S = robot (start)
G = goal position
e.g.
S|_|_|_|X
X|_|X|_|_
_|_|X|_|X
_|_|_|_|_
X|X|_|_|G
"""
from collections import deque

#maze is unchanged, remains same throughout problem
maze = [
    ['S', '.', '.', '.', '#'],
    ['#', '.', '#', '.', '.'],
    ['.', '.', '#', '.', '#'],
    ['.', '.', '.', '.', '.'],
    ['#', '#', '.', '.', 'G']
]

def is_valid(maze, row, col):
    '''
    is travelling to that pos valid? check if theres wall or within range
    '''
    if not(0 <= row < 5 and 0 <= col < 5):
        return False

    if maze[row][col] != '#':
        return True
    return False


print(is_valid(maze,row=0, col=0))
print(is_valid(maze,row=1, col=0))
print(is_valid(maze,row=4, col=2))

def get_successors(maze, current):
    #current is the agent's current position
    #suppose curr = [0,1]. it can go down(1,1), left (0,0) or right(0,2)
    '''
    four possible states for each agent:
        Up --> row + 1
        Down --> Row - 1
        Left --> Col -1
        Right --> Col + 1
    '''
    directions = [
    (-1, 0),  # up
    (1, 0),   # down
    (0, -1),  # left
    (0, 1)    # right
    ]
    succesors = []
    row,col = current
    for i in directions:
        r, c = i
        new_row = row + r
        new_col = col + c
        
        state = is_valid(maze,new_row,new_col)
      
        if state:
            succesors.append((new_row,new_col))
    return succesors

print(get_successors(maze, (0, 1)))

# [(1, 1), (0, 0), (0, 2)])

def bfs(maze, start, goal):
    '''
    breadth first search
    '''
    queue = deque([start])
    visited = set()
    visited.add(start)
    print(visited)

    #n = queue.popleft()
    while queue:
        #getting node children (succesors)
        current = queue.popleft()
        succesors = get_successors(maze,current)
        for i in succesors:
            if i not in visited:
                current = i
                visited.add(current)
                queue.append(current)

            if current == goal:
                return True

    return False

print(bfs(maze,start=(0,0),goal=(4,4)))