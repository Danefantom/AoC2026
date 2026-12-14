#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 13 13:28:29 2026

@author: danielholst
"""


filename = "input.txt"

with open(filename, 'r') as f:
    data = f.readlines()
    
with open(filename, 'r') as f:
    pdata = f.readlines()

candidates = set()
candidates.add((2026,2026))

def check_values(comp, comp_val, op, op_val, item):
    retset = set()
    
    min_val_in = min(item[0],item[1])
    max_val_in = max(item[0],item[1])
    
    min_val = 0
    max_val = 0
    
    if op == "-":
        calc0 = op_val - item[0]
        calc1 = op_val - item[1]
        
        min_val = min(calc0,calc1)
        max_val = max(calc0,calc1)
    
    if op == "+":
        calc0 = item[0]-op_val
        calc1 = item[1]-op_val
        
        min_val = min(calc0,calc1)
        max_val = max(calc0,calc1)
    
    if comp == "<":
        if max_val < comp_val:
            retset.add((min_val,max_val))
        elif min_val < comp_val:
            retset.add((min_val,comp_val-1))
        
        #Should also see if item should be passed right through
        if min_val_in >= comp_val:
            retset.add((min_val_in,max_val_in))
        elif max_val_in >= comp_val:
            retset.add((min_val_in, max_val_in))
            
    if comp == ">":
        if min_val > comp_val:
            retset.add((min_val,max_val))
        elif max_val > comp_val:
            retset.add((comp_val+1,max_val))
            
        #Should also see if item should be passed right through
        if max_val_in <= comp_val:
            retset.add((min_val_in,max_val_in))
        elif min_val_in <= comp_val:
            retset.add((min_val_in, comp_val))
            
            
    return retset
        
    

#Should search intervals backwards
data.reverse()
for index, row in enumerate(data):
    row = row.rstrip()
    row = row.split(" ")
    
    #print(row)
    print("Progress " + str((index+1)/len(data)))
    next_candidates = set()
    for item in candidates:
        
        if len(row) == 9:
            #Conditional op
            #Which integers are consistent with the condition
            #Should check if value can directly pass also
            truth_value = False
            
            comp = row[7]
            comp_val = int(row[8])
            op = ""
            op_val = 0
            if row[4] == "acc":
                #Subtraction:
                op="-"
                op_val = int(row[2])
            else:
                #Addition:
                op="+"
                op_val = int(row[4])
            
            gen_values = check_values(comp, comp_val, op, op_val, item)
            
            next_candidates.update(gen_values)
                

        #Pass straight ahead
        else:
            if row[4] == "acc":
                #Subtraction is now addition:
                new_item0 = int(row[2])-item[0]
                new_item1 = int(row[2])-item[1]
                

            else:
                #Addition is now substraction:
                new_item0 = item[0] - int(row[4])
                new_item1 = item[1] - int(row[4])
                
            min_val = min(new_item0,new_item1)
            max_val = max(new_item0,new_item1)
            new_item = (min_val, max_val)
            next_candidates.add(new_item)
    
    #Merge sets
    int_list = list(next_candidates)
    sort_int = sorted(int_list, key=lambda iv: -1*iv[0])
    
    ret_list = []
    merge_found = True
    
    #print(sort_int)
    
    while merge_found:
        
        ret_list = []
        merge_found = False
        
        while len(sort_int) != 0:
            
            item0 = sort_int.pop()
            if len(sort_int) > 0:
                item1 = sort_int.pop()
                
                if abs(item0[1]-item1[0]) <= 1:
                    #Found merge
                    merge_found = True
                    max_val = max(item0[1], item1[1])
                    ret_list.append((item0[0],max_val))
                
                else:
                    ret_list.append(item0)
                    sort_int.append(item1)
            
            else:
                ret_list.append(item0)
            
        sort_int = ret_list.copy()
        #sort_int = sorted(sort_int, key=lambda iv: iv[0])
 
    candidates = sort_int
    #print(candidates)
  
count_solutions = 0
for item in candidates:
    count_solutions += abs(item[0]-item[1])+1
print(count_solutions)
