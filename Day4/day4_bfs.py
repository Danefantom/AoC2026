#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 10:18:17 2026

@author: danielholst
"""

import time
start_time = time.time()

filename = "input.txt"

with open(filename, 'r') as f:
    data = f.readlines() # read raw lines into an array

big_boy_string = []

for item in data:
    item = item.rstrip()
    big_boy_string += list(item)

total = 0
item = big_boy_string
    
for i in range(1,len(item)):
    
    cand_string = list(item[:i])
    cand_works = True
    
    for j in range(0,len(item)-i):
        
        if cand_string[j % len(cand_string)] != item[j+i]:
            
            if item[j+i] == "?":
                continue
            
            elif cand_string[j % len(cand_string)] == "?":
                cand_string[j % len(cand_string)] = item[j+i]
            
            else:
                cand_works = False
                break
    
    if cand_works:
        print(cand_string)
        total+= len(cand_string)
        break
                
print(total)
print("--- %s seconds ---" % (time.time() - start_time))
                        
            
        
        