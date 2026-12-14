#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 13:28:29 2026

@author: danielholst
"""
import heapdict
from functools import lru_cache
import numpy as np

#Read-data
filename = "input.txt"

with open(filename, 'r') as f:
    data = f.readlines()
   
data_new = []
for row in data:
    row = row.rstrip()
    row = row.split()
    data_new.append(row)
data = data_new
    
    
map_dict = {}

start_index = 0
no_room = True
recmode = False
mapmod = False
rec = []
nom = []
title = ""
i=0   
while i < len(data):

    #print(data[i])
    if no_room:
        title_row = data[i]
        title = title_row[1][1]
        no_room = False
        recmode = True
        i=i+2
        continue
    
    if recmode and len(data[i]) != 0:
        rec.append(list(data[i][0]))
        i=i+1
        continue
        
    elif recmode:
        recmode = False
        mapmod = True
        i=i+1
        continue
    
    if mapmod and len(data[i]) != 0:
        nom.append(list(data[i][0]))
        i=i+1
        continue
    
    elif mapmod:
        map_dict[title] = [rec.copy(), nom.copy()]
        mapmod = False
        no_room = True
        i=i+2
        rec = []
        nom = []
        #print("Completed " + title)
        continue

map_dict[title] = [rec.copy(), nom.copy()]

room_size = len(map_dict[title][0])


    
def pathfinder(start,end,chart):
    
    total_cost = 0
    h = heapdict.heapdict()
    visited = {}
    
    h[start] = 0
    visited[start] = 1
    
    while True:
        
        if len(h) == 0:
            #No path
            return -1
        
        item = h.popitem()
        cord = item[0]
        cost = item[1]
        
        #Check neighbours in grid:
        #Up
        if cord[0] > 0:
            new_cor = tuple([cord[0]-1,cord[1]])
            if chart[int(cord[0]-1)][int(cord[1])] != "#" and (not new_cor in visited.keys()):
                
                if new_cor == end:
                    #print(cost + 1)
                    total_cost += cost+1
                    break
                
                visited[new_cor] = 1
                h[new_cor] = cost+1
            
        #Down
        if cord[0]+1 < len(chart):
            new_cor = tuple([cord[0]+1,cord[1]])
            if chart[int(cord[0]+1)][int(cord[1])] != "#" and (not new_cor in visited.keys()):
                
                
                if new_cor == end:
                    #print(cost + 1)
                    total_cost += cost+1
                    break
                
                visited[new_cor] = 1
                h[new_cor] = cost+1
            
        #Left
        if cord[1] > 0:
            new_cor = tuple([cord[0],cord[1]-1])
            if chart[int(cord[0])][int(cord[1]-1)] != "#" and (not new_cor in visited.keys()):
                
                if new_cor == end:
                    #print(cost + 1)
                    total_cost += cost+1
                    break
                
                visited[new_cor] = 1
                h[new_cor] = int(cost+1)
        
        #Right
        if cord[1]+1 < len(chart):
            new_cor = tuple([cord[0],cord[1]+1])
            if chart[int(cord[0])][int(cord[1]+1)] != "#" and (not new_cor in visited.keys()):
                
                if new_cor == end:
                    #print(cost + 1)
                    total_cost += cost+1
                    break
                
                visited[new_cor] = 1
                h[new_cor] = cost+1
        #print('Frontier: ', list(h.items()))
    return total_cost

def pathfinder_mod(start,end, chart, cost_dict):
    global move_res
    #Up, Right, Down, Left
    #0, 1, 2, 3
    
    h = heapdict.heapdict()
    visited = {}
    
    h[start] = 0
    visited[start] = 1
    
    print("New start")
    print(start)
    print(end)
    
    while True:
        
        if len(h) == 0:
            #No path
            print("Got stuck") 
            return -1
        
        max_len = len(chart)
        item = h.popitem()
        cord = item[0]
        
        cory = cord[0]
        corx = cord[1]
        direc = cord[2]
        
        cost = item[1]
        
        tile = chart[cory][corx]
        
        print(list(h)) 
        print(cord)
        print(tile)
        
        for i in range(4):
            
            if i == direc:
                continue
            
            elif i == 0:
                #Move up
                if cost_dict[tile][direc][0] != -1:
                    new_cost = cost + cost_dict[tile][direc][0]+1
                    if (cory,corx,0) == end:
                        print("Found path!")
                        return new_cost-1
                    if cory > 0:
                        print("Moved up")
                        #Enters next room in down position
                        new_cor = (cory-1,corx,2)
                        if (not new_cor in visited.keys()):
                            visited[new_cor] = 1
                            h[new_cor] = new_cost
            elif i == 1:
                #Move right 
                if cost_dict[tile][direc][1] != -1:
                    new_cost = cost + cost_dict[tile][direc][1]+1
                    if (cory,corx,1) == end:
                        print("Found path!")
                        return new_cost-1
                    if corx < max_len-1:
                        print("Moved right")
                        #Enters next room in left position
                        new_cor = (cory,corx+1,3)
                        if (not new_cor in visited.keys()):
                            visited[new_cor] = 1
                            h[new_cor] = new_cost
            elif i == 2:
                #Move down
                if cost_dict[tile][direc][2] != -1:
                    new_cost = cost + cost_dict[tile][direc][2]+1
                    if (cory,corx,2) == end:
                        print("Found path!")
                        return new_cost-1
                    if cory < max_len-1:
                        print("Moved down")
                        #Enters next room in up position
                        new_cor = (cory+1,corx,0)
                        if (not new_cor in visited.keys()):
                            visited[new_cor] = 1
                            h[new_cor] = new_cost
            elif i == 3:
                #Move left
                if cost_dict[tile][direc][3] != -1:
                    new_cost = cost + cost_dict[tile][direc][3]+1
                    if (cory,corx,3) == end:
                        print("Found path!")
                        return new_cost-1
                    if corx > 0:
                        print("Moved left")
                        #Enters next room in right position
                        new_cor = (cory,corx-1,1)
                        if (not new_cor in visited.keys()):
                            visited[new_cor] = 1
                            h[new_cor] = new_cost
        print(list(h))

move_res = {}
for key in map_dict.keys():
    mapp = map_dict[key][1]
    #Up, Right, Down, Left
    #0, 1, 2, 3
    costs = [[0]*4 for i in range(4)]
    ind_ref = len(mapp)
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            
            match i:
                case 0:
                    start = (0,ind_ref//2) 
                case 1:
                    start = (ind_ref//2,ind_ref-1)
                case 2:
                    start = (ind_ref-1,ind_ref//2)
                case 3:
                    start = (ind_ref//2,0)
            
            match j:
                case 0:
                    end = (0,ind_ref//2) 
                case 1:
                    end = (ind_ref//2,ind_ref-1)
                case 2:
                    end = (ind_ref-1,ind_ref//2)
                case 3:
                    end = (ind_ref//2,0)
            
            costs[i][j] = pathfinder(start, end, mapp)
            #print("found")
    move_res[key] = costs

#Cache res of each tiling
move_tile = {}

for key in map_dict.keys():
    mapp = map_dict[key][0]
    #Up, Right, Down, Left
    #0, 1, 2, 3
    ind_ref = len(mapp)
    costs = [[0]*4 for i in range(4)]
    
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            
            match i:
                case 0:
                    start = (0,ind_ref//2, 0) 
                case 1:
                    start = (ind_ref//2,ind_ref-1, 1)
                case 2:
                    start = (ind_ref-1,ind_ref//2, 2)
                case 3:
                    start = (ind_ref//2,0, 3)
            
            match j:
                case 0:
                    end = (0,ind_ref//2, 0) 
                case 1:
                    end = (ind_ref//2,ind_ref-1, 1)
                case 2:
                    end = (ind_ref-1,ind_ref//2, 2)
                case 3:
                    end = (ind_ref//2,0, 3)
            
            costs[i][j] = pathfinder_mod(start, end, mapp,move_res)
            #print("found")
    move_tile[key] = costs
    
 
            
#Only possible to connect to middle edges in grid!

#Recursivly determine cost of moving at layer n!
#Need to use some kind of memoization

level_depth = 9
costs_all = [{} for i in range(level_depth)]

@lru_cache()
def determine_cost(level):
    global costs_all
    
    if level == 0:
        costs_all[level] = move_res
        return move_res
    
    else:
        
        for key in map_dict.keys(): 
            
            mapp = map_dict[key][0]
            level_dict = costs_all[level]
            
            #Up, Right, Down, Left
            #0, 1, 2, 3
            ind_ref = len(mapp)
            costs = [[0]*4 for i in range(4)]
            
            cost_dict = determine_cost(level-1)
            
            for i in range(4):
                for j in range(4):
                    if i == j:
                        continue
                    
                    match i:
                        case 0:
                            start = (0,ind_ref//2, 0) 
                        case 1:
                            start = (ind_ref//2,ind_ref-1, 1)
                        case 2:
                            start = (ind_ref-1,ind_ref//2, 2)
                        case 3:
                            start = (ind_ref//2,0, 3)
                    
                    match j:
                        case 0:
                            end = (0,ind_ref//2, 0) 
                        case 1:
                            end = (ind_ref//2,ind_ref-1, 1)
                        case 2:
                            end = (ind_ref-1,ind_ref//2, 2)
                        case 3:
                            end = (ind_ref//2,0, 3)
                    
                    costs[i][j] = pathfinder_mod(start, end, mapp, cost_dict)
                    #print("found")
                    
            level_dict[key] = costs
        return level_dict
        
    
topcost = determine_cost(level_depth-1)

print(pathfinder_mod((ind_ref//2,0, 3),(ind_ref//2,ind_ref-1, 1),map_dict["T"][0],topcost))

    

        


    
    
    
    

