#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Dec 12 16:20:37 2026

@author: danielholst
"""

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

def metric(pos,end):
    retval = 0
    for i in range(len(pos)):
        val = 0
        val += abs(pos[i][0]-end[i][0])
        val += abs(pos[i][1]-end[i][1])
        retval = max(val,retval)
    
    return retval

def gen_cord(cord, direc):
    global grid
    
    match direc:
        #Up
        case 0:
            new_cord = list(cord)
            for i in range(len(cord)):
                comp = list(cord[i])
                if grid[comp[0]-1][comp[1]] != "#":
                    new_cord[i] = tuple([comp[0]-1,comp[1]])
            return tuple(new_cord)
                    
        #Right
        case 1:
            new_cord = list(cord)
            for i in range(len(cord)):
                comp = list(cord[i])
                if grid[comp[0]][comp[1]+1] != "#":
                    new_cord[i] = tuple([comp[0],comp[1]+1])
            return tuple(new_cord)
        #Down
        case 2:
            new_cord = list(cord)
            for i in range(len(cord)):
                comp = list(cord[i])
                if grid[comp[0]+1][comp[1]] != "#":
                    new_cord[i] = tuple([comp[0]+1,comp[1]])
            return tuple(new_cord)
        #Left
        case 3:
            new_cord = list(cord)
            for i in range(len(cord)):
                comp = list(cord[i])
                if grid[comp[0]][comp[1]-1] != "#":
                    new_cord[i] = tuple([comp[0],comp[1]-1])
            return tuple(new_cord)
        
costs = []     
for index, grid in enumerate(grids):


    vals = pos_list[index]
    start_pos = []
    end_pos = []
    for i in range(len(vals)):
        start_pos.append(vals[i][0])
        end_pos.append(vals[i][1])
    
    start_pos = tuple(start_pos)
    end_pos = tuple(end_pos)
    
    h = heapdict.heapdict()
    visited = {}
    h[start_pos] = (metric(start_pos,end_pos),metric(start_pos,end_pos))
    
    found_sol = False
    total_cost = 0
    
    while True:
        
        if found_sol:
            break
        item = h.popitem()
        cords = item[0]
        cost = item[1]
        
        if cords == ((5, 5), (4, 11), (4, 17)):
            print("here")
        
        
        for i in range(4):
            new_cord = gen_cord(cords,i)
            
            if new_cord == end_pos:
                #print(cost + 1)
                total_cost = cost[0]+1-metric(cords,end_pos)
                found_sol = True
                break
                
            if not new_cord in visited.keys():
                #Do I accidentally overwrite a cheaper path?
                if new_cord in h:
                    old_cost = h[new_cord] #Includes metric cost
                    if old_cost[0] > cost[0]+1+metric(new_cord,end_pos)-metric(cords,end_pos):
                        h[new_cord] = (cost[0]+1+metric(new_cord,end_pos)-metric(cords,end_pos), metric(new_cord,end_pos))
                else:
                    h[new_cord] = (cost[0]+1+metric(new_cord,end_pos)-metric(cords,end_pos), metric(new_cord,end_pos))            
                    visited[cords] = cost[0]-metric(cords,end_pos)            
            else:
                old_mov_cost = visited[new_cord]
                if cost[0]+1-metric(cords,end_pos) < old_mov_cost:
                    visited[new_cord] = cost[0]+1-metric(cords,end_pos)
                    h[new_cord] = (cost[0]+1+metric(new_cord,end_pos)-metric(cords,end_pos), metric(new_cord,end_pos))
        
        
        #print('Frontier: ', h.peekitem())
    print("Done: " + str((index+1)/len(grids)))
    costs.append(total_cost)
print(costs)