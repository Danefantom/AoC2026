filename = "input.txt"
import re

with open(filename, 'r') as f:
    data = f.readlines()

max_int = 0
candidates = set([])

for item in data:
    nmbrs = re.findall('\d+', item)
    for nmbr in nmbrs:
        candidates.add(int(nmbr))
        max_int = max(max_int,int(nmbr))
    
#Make adjecency matrix 

adj = [[0]*max_int for i in range(max_int)]

for item in data:
    nmbrs = re.findall('\d+', item)
    start_int = -1
    for i in range(len(nmbrs)):
        if i == 0:
            start_int = int(nmbrs[i])-1
        else:
            connection = int(nmbrs[i])-1
            adj[start_int][connection] = 1
            adj[connection][start_int] = 1


#Corners == 2 connections
#Edges == 3 connections
#Connections to corners should be removed
#Remove corners iterativly until only one remain


while len(candidates) > 1:

    print(len(candidates))
    remove = set([])    
    #Find corners and edges
    for value in candidates:
        if sum(adj[value-1]) < 4:
            remove.add(value)
    
    print(remove)
    for value in remove:
        candidates.remove(value)
        for i in range(max_int):
            if adj[value-1][i] == 1:
                adj[i][value-1] = 0
                adj[value-1][i] = 0
        
print(candidates)

#%%

def psec(grid, s, radius=2):
    start = max(0, s - radius)
    end = s + radius + 1  # +1 because Python's upper slice bound is exclusive
    
    section = [row[start:end] for row in grid[start:end]]
    
    for row in section:
        print(row)

import itertools
import numpy as np

filename = "input.txt"
import re

with open(filename, 'r') as f:
    data = f.readlines()

max_int = 0
candidates = set([])

for item in data:
    nmbrs = re.findall('\d+', item)
    for nmbr in nmbrs:
        candidates.add(int(nmbr))
        max_int = max(max_int,int(nmbr))
    
#Make adjecency matrix 

adj = [np.array([0]*max_int) for i in range(max_int)]

for item in data:
    nmbrs = re.findall('\d+', item)
    start_int = -1
    for i in range(len(nmbrs)):
        if i == 0:
            start_int = int(nmbrs[i])-1
        else:
            connection = int(nmbrs[i])-1
            adj[start_int][connection] = 1
            adj[connection][start_int] = 1

#Can build out coordinates from the center
#There are 24 starting configuration, but only one 
#makes it possible to build up the original map

center = 1298

candidates = set([])
for i in range(max_int):
    if adj[center-1][i] == 1:
        candidates.add(i+1)
        
combs = list(itertools.permutations(candidates))

#Work through the 4! starting configurations
#There will be 8 that works (4 rotations + 1 reflection)

sh = 41//2
sv = 41//2
nmbr_levels = 41//2

incorrect = False

for item in combs:
    
    grid = [[-1]*41 for i in range(41)]
    grid[sh][sv] = center
    
    #Level 1 edges
    grid[sv-1][sh]   = item[0]
    grid[sv][sh+1]   = item[1]
    grid[sv+1][sh]   = item[2]
    grid[sv][sh-1]   = item[3]
    
    #Add corners 1
    indices = np.where((adj[item[0]-1] != 0) 
                   & (adj[item[0]-1]==adj[item[1]-1])
                   )[0]
    indices =  indices[indices != center-1]
    if len(indices) != 1:
        #Wrong inital guess
        continue
    
    else:
        grid[sh-1][sv+1]   = int(indices[0]+1)
    
    
    #Add corners 2
    indices = np.where((adj[item[1]-1] != 0) 
                   & (adj[item[1]-1]==adj[item[2]-1])
                   )[0]
    indices =  indices[indices != center-1]
    
    if len(indices) != 1:
        #Wrong inital guess
        continue
    else:
        grid[sh+1][sv+1]   = int(indices[0]+1)

    #Add corners 3
    indices = np.where((adj[item[2]-1] != 0) 
                   & (adj[item[2]-1]==adj[item[3]-1])
                   )[0]
    indices =  indices[indices != center-1]
    
    if len(indices) != 1:
        #Wrong inital guess
        continue
    else:
        grid[sh+1][sv-1]   = int(indices[0]+1)


    #Add corners 4
    indices = np.where((adj[item[3]-1] != 0) 
                   & (adj[item[3]-1]==adj[item[0]-1])
                   )[0]
    indices =  indices[indices != center-1]
    
    if len(indices) != 1:
        #Wrong inital guess
        continue
    else:
        grid[sh-1][sv-1]   = int(indices[0]+1)


    break
    
        
for i in range(1,nmbr_levels-1):
    
    #Top
    value = grid[sv-i][sh]
    con1 = grid[sv-i][sh-1]
    con2 = grid[sh-i][sh+1]
    con3 = grid[sh-i+1][sh]
    
    index = np.where((adj[value-1] != 0))[0]
    index =  index[index != con1-1]
    index =  index[index != con2-1]
    index =  index[index != con3-1]
    
    if(len(index) != 1):
        print("Top: Somthing strange at level: " + str(i+1))
        print(index)
        break
    else:
        #print("Unique candidate found!")
        grid[sv-i-1][sh] = int(index[0]+1)
        #psec(grid,sh,radius=2)
    
    #Top edge minus corners
    for p in range(0,i):
        #Left
        value = grid[sv-i-1][sh-p]
        c1 = grid[sv-i][sh-1-p]
        c2 = grid[sv-i][sh-p]
                
        index = np.flatnonzero((adj[c1-1] == adj[value-1]) & (adj[value-1] != 0))
        index =  index[index != c2-1]
        
        grid[sv-i-1][sh-1-p] = int(index[0]+1)
        
        #Right
        value = grid[sv-i-1][sh+p]
        c1 = grid[sv-i][sh+1+p]
        c2 = grid[sv-i][sh+p]
        
        index = np.flatnonzero((adj[c1-1] == adj[value-1]) & (adj[value-1] != 0))
        index =  index[index != c2-1]
        
        grid[sv-i-1][sh+1+p] = int(index[0]+1)
        psec(grid,sh,radius=2)
        
        
    
    #Right
    value = grid[sv][sh+i]
    con1 = grid[sv-1][sh+i]
    con2 = grid[sv+1][sh+i]
    con3 = grid[sv][sh+i-1]
    
    index = np.where((adj[value-1] != 0))[0]
    index =  index[index != con1-1]
    index =  index[index != con2-1]
    index =  index[index != con3-1]
    
    if(len(index) != 1):
        print("Right: Somthing strange at level: " + str(i+1))
        print(index)
    else:
        #print("Unique candidate found!")
        grid[sv][sh+i+1] = int(index[0]+1)
    
    #Right edge minus corners
    for p in range(0,i):
        #Up
        value = grid[sv-p][sh+i+1]
        c1 = grid[sv-p-1][sh+i]
        c2 = grid[sv-p][sh+i]
        
        index = np.flatnonzero((adj[c1-1] == adj[value-1]) & (adj[value-1] != 0))
        index =  index[index != c2-1]
        grid[sv-p-1][sh+i+1] = int(index[0]+1)
        
        #Down
        value = grid[sv+p][sh+i+1]
        c1 = grid[sv+p+1][sh+i]
        c2 = grid[sv+p][sh+i]
        
        index = np.flatnonzero((adj[c1-1] == adj[value-1]) & (adj[value-1] != 0))
        index =  index[index != c2-1]
        
        grid[sv+p+1][sh+i+1] = int(index[0]+1)
    
    
    #Bottom
    value = grid[sv+i][sh]
    con1 = grid[sv+i][sh-1]
    con2 = grid[sv+i][sh+1]
    con3 = grid[sv+i-1][sh]
    
    index = np.where((adj[value-1] != 0))[0]
    index =  index[index != con1-1]
    index =  index[index != con2-1]
    index =  index[index != con3-1]
    
    if(len(index) != 1):
        print("Bottom: Somthing strange at level: " + str(i+1))
        print(index)
        break
    else:
        #print("Unique candidate found!")
        grid[sv+i+1][sh] = int(index[0]+1)
    
    
    #Bottom edge minus corners
    for p in range(0,i):
        #Left
        value = grid[sv+i+1][sh-p]
        c1 = grid[sv+i][sh-p-1]
        c2 = grid[sv+i][sh-p]
        
        index = np.flatnonzero((adj[c1-1] == adj[value-1]) & (adj[c1-1] != 0))
        index =  index[index != c2-1]
        grid[sv+i+1][sh-p-1] = int(index[0]+1)
        
        #Right
        value = grid[sv+i+1][sh+p]
        c1 = grid[sv+i][sh+p+1]
        c2 = grid[sv+i][sh+p]
        
        index = np.flatnonzero((adj[c1-1] == adj[value-1]) & (adj[c1-1] != 0))
        index =  index[index != c2-1]
        grid[sv+i+1][sh+p+1] = int(index[0]+1)
    
    #Left
    value = grid[sv][sh-i]
    con1 = grid[sv-1][sh-i]
    con2 = grid[sv+1][sh-i]
    con3 = grid[sv][sh-i+1]
    
    index = np.where((adj[value-1] != 0))[0]
    index =  index[index != con1-1]
    index =  index[index != con2-1]
    index =  index[index != con3-1]
    
    if(len(index) != 1):
        print("Left: Somthing strange at level: " + str(i+1))
        print(index)
        break
    else:
        #print("Unique candidate found!")
        grid[sv][sh-i-1] = int(index[0]+1)
    
    #Left edge minus corners
    for p in range(0,i):
        #Up
        value = grid[sv-p][sh-i-1]
        c1 = grid[sv-p-1][sh-i]
        c2 = grid[sv-p][sh-i]
        
        index = np.flatnonzero((adj[c1-1] == adj[value-1]) & (adj[value-1] != 0))
        index =  index[index != c2-1]
        
        grid[sv-p-1][sh-i-1] = int(index[0]+1)
        
        #Down
        value = grid[sv+p][sh-i-1]
        c1 = grid[sv+p+1][sh-i]
        c2 = grid[sv+p][sh-i]
        
        index = np.flatnonzero((adj[c1-1] == adj[value-1]) & (adj[value-1] != 0))
        index =  index[index != c2-1]
        grid[sv+p+1][sh-i-1] = int(index[0]+1)
        
    
    #psec(grid,sv,radius =3)
    #Fix corners
    
    #Upper right
    value = grid[sv-i][sh+i]
    con1 = grid[sv-i-1][sh+i]
    con2 = grid[sv-i][sh+i+1]
    
    index = np.flatnonzero((adj[con1-1] == adj[con2-1]) & (adj[con1-1] != 0))
    index =  index[index != value-1]
    
    if(len(index) != 1):
        print("Corner UR: Somthing strange at level: " + str(i+1))
        print(index)
        psec(grid, sv)
        break
    else:
        #print("Unique candidate found!")
        grid[sv-i-1][sh+i+1] = int(index[0]+1)
    
    
    #Lower right
    value = grid[sv+i][sh+i]
    con1 = grid[sv+i][sh+i+1]
    con2 = grid[sv+i+1][sh+i]
    
    index = np.flatnonzero((adj[con1-1] == adj[con2-1]) & (adj[con1-1] != 0))
    index =  index[index != value-1]
    
    if(len(index) != 1):
        print("Corner LR: Somthing strange at level: " + str(i+1))
        print(index)
        break
    else:
        #print("Unique candidate found!")
        grid[sv+i+1][sh+i+1] = int(index[0]+1)
        
    #Lower left
    value = grid[sv+i][sh-i]
    con1 = grid[sv+i][sh-i-1]
    con2 = grid[sv+i+1][sh-i]
    
    index = np.flatnonzero((adj[con1-1] == adj[con2-1]) & (adj[con1-1] != 0))
    index =  index[index != value-1]
    
    if(len(index) != 1):
        print("Corner LL: Somthing strange at level: " + str(i+1))
        print(index)
        break
    else:
        #print("Unique candidate found!")
        grid[sv+i+1][sh-i-1] = int(index[0]+1)
        
    
    #Upper left
    value = grid[sv-i][sh-i]
    con1 = grid[sv-i][sh-i-1]
    con2 = grid[sv-i-1][sh-i]
    
    
    index = np.flatnonzero((adj[con1-1] == adj[con2-1]) & (adj[con1-1] != 0))
    index =  index[index != value-1]
    
    if(len(index) != 1):
        print("Corner UL: Somthing strange at level: " + str(i+1))
        print(index)
        break
    else:
        #print("Unique candidate found!")
        grid[sv-i-1][sh-i-1] = int(index[0]+1)
    

for i in range(len(grid)):
    for j in range(len(grid)):
        
        if grid[i][j] == 2026 or grid[i][j] == 1 or grid[i][j] == 2 or grid[i][j] == 3:
            print("Value: " + str(grid[i][j]) + " At coordinates (i,j): " + str(i)+","+str(j))


#%%

c1 = np.array([27,36])
c2 = np.array([9,7])
c3 = np.array([36,31])

ref1 = np.array([47,30])
ref2 = np.array([29,59])
ref3 = np.array([56,35])

dest = np.array([24,9])

## Our cordinate system is flipped in the x-direction (y,x) --> (y,-x)

d1 = dest-c1
d1[1] = -1*d1[1]
d2 = dest-c2
d2[1] = -1*d2[1]
d3 = dest-c3
d3[1] = -1*d3[1]

print(ref1+d1)
print(ref2+d2)
print(ref3+d3)
