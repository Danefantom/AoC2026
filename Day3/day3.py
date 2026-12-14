#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:17:02 2026

@author: danielholst
"""


filename = "input.txt"

with open(filename, 'r') as f:
    data = f.readlines() # read raw lines into an array

nmbr_squares = 0
size = len(data)

for i in range(size):
    for j in range(size):
        
        if data[i][j] == "#":
            #Square candidate
            
            max_index = max(i,j)
            max_jump = size-max_index
            
            for k in range(1,max_jump):
                if (data[i+k][j+k] == "#") and (data[i][j+k] == "#") and (data[i+k][j] == "#"):
                    nmbr_squares+=1
                    
print(nmbr_squares)

#%% With rotation


filename = "input.txt"

with open(filename, 'r') as f:
    data = f.readlines() # read raw lines into an array

nmbr_squares = 0
size = len(data)

for i in range(size):
    for j in range(size):
        
        if data[i][j] == "#":
            #Square candidate
            
            
            for k in range(1,size):
                
                if i+k < size and j+k < size:
                    if (data[i+k][j+k] == "#") and (data[i][j+k] == "#") and (data[i+k][j] == "#"):
                        nmbr_squares+=1
                        
                #For each with step k we need to check for k-1 rotated versions
                
                for p in range(1,k):
                    if i+p < size and j+k-p >= 0 and j+k-p < size and i+k < size and j-p >= 0:
                        if data[i+p][j+k-p] == "#":
                            if data[i+k][j+k-2*p] == "#":
                                if data[i+k-p][j-p] == "#":
                                    nmbr_squares+=1
                    
                
print(nmbr_squares)