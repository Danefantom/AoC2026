#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:17:02 2026

@author: danielholst
"""


path="roygbv"
start_index = 0
test_string = "obbvb"
filename = "input2.txt"
with open(filename) as file:
    lines = [line.rstrip() for line in file]
    
lines = lines[0]
cost = 0

for i in range(len(lines)):
    dest = lines[i]
    
    if path[start_index] == dest:
        cost += 6
        continue
    
    else:
        jump = 0
        while not path[(start_index+jump)%len(path)] == dest:
            jump += 1
        cost += jump
        start_index = (start_index+jump)%len(path)

print(cost)

#%%


path="roygbv"
start_index = 0
test_string = "vrvbvg"
filename = "input2.txt"


with open(filename) as file:
    lines = [line.rstrip() for line in file]
    
lines = lines[0]

sort_func = {}

sort_func['r'] = 0
sort_func['o'] = 5
sort_func['y'] = 4
sort_func['g'] = 3
sort_func['b'] = 2
sort_func['v'] = 1


active_string = lines 

sorted_lines = sorted(active_string, key=sort_func.get)

cost = 0

for i in range(len(sorted_lines)):
    dest = sorted_lines[i]
    
    if path[start_index] == dest:
        cost += 6
        continue
    
    else:
        jump = 0
        while not path[(start_index+jump)%len(path)] == dest:
            jump += 1
        cost += jump
        start_index = (start_index+jump)%len(path)

print(cost)


#%% Part 2


path="roygbv"
start_index = 0
test_string = "vrvbvg"
filename = "input2.txt"

active_string = test_string 

with open(filename) as file:
    lines = [line.rstrip() for line in file]
    
lines = lines[0]
letters_left = [0]*6

for i in range(len(active_string)):
    letters_left[path.find(active_string[i])] += 1

#At every point it the most expensive path is to go to yourself

cost = 0
for i in range(len(active_string)):
    
    for i in range(6):
        if letters_left[(start_index-i) % 6] > 0:
            cost += 6-i
            start_index = (start_index-i) % 6

print(cost)

