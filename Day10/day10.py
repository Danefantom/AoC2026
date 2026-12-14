import heapdict
import math 
filename = "input.txt"

with open(filename, 'r') as f:
    data = f.readlines()
    
    
    
grids = []

start_index = 0

for i in range(len(data)):
    if len(data[i]) == 1:
        grids.append(data[start_index:i])
        start_index = i+1
grids.append(data[start_index::])
    

#From left to right, robots and safe zone
pos_list = []

for grid in grids:
    robot = -1
    safe_zone = -1
    pos = []
    for col in range(len(grid[0])):
        for row in range(len(grid)):
            
            #Robot
            if grid[row][col] == "@":
                robot = [row,col]
            elif grid[row][col] == "S":
                safe_zone = [row,col]
                
            if robot != -1 and safe_zone != -1:
                pos.append([tuple(robot),tuple(safe_zone)])
                robot = -1
                safe_zone = -1
                
    pos_list.append(tuple(pos))

vals = []
for index, grid in enumerate(grids):
    total_cost = 0
    
    for [rob_start, safe_ind] in pos_list[index]:
            
        h = heapdict.heapdict()
        visited = {}
        
        h[rob_start] = 0
        visited[rob_start] = 1
        
        while True:
            item = h.popitem()
            cord = item[0]
            cost = item[1]
            
            #Check neighbours in grid:
            #Up
            new_cor = tuple([cord[0]-1,cord[1]])
            if grid[int(cord[0]-1)][int(cord[1])] != "#" and (not new_cor in visited.keys()):
                
                if new_cor == safe_ind:
                    #print(cost + 1)
                    total_cost += cost+1
                    break
                
                visited[new_cor] = 1
                h[new_cor] = cost+1
                
            #Down
            new_cor = tuple([cord[0]+1,cord[1]])
            if grid[int(cord[0]+1)][int(cord[1])] != "#" and (not new_cor in visited.keys()):
                
                
                if new_cor == safe_ind:
                    #print(cost + 1)
                    total_cost += cost+1
                    break
                
                visited[new_cor] = 1
                h[new_cor] = cost+1
                
            #Left
            new_cor = tuple([cord[0],cord[1]-1])
            if grid[int(cord[0])][int(cord[1]-1)] != "#" and (not new_cor in visited.keys()):
                
                if new_cor == safe_ind:
                    #print(cost + 1)
                    total_cost += cost+1
                    break
                
                visited[new_cor] = 1
                h[new_cor] = int(cost+1)
            
            #Right
            new_cor = tuple([cord[0],cord[1]+1])
            if grid[int(cord[0])][int(cord[1]+1)] != "#" and (not new_cor in visited.keys()):
                
                if new_cor == safe_ind:
                    #print(cost + 1)
                    total_cost += cost+1
                    break
                
                visited[new_cor] = 1
                h[new_cor] = cost+1
            #print('Frontier: ', list(h.items()))
    vals.append(total_cost)
print(math.prod(vals))
            
    
                