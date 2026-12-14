#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 10:18:17 2026

@author: danielholst
"""

filename = "longboi.txt"

with open(filename, 'r') as f:
    data = f.readlines() # read raw lines into an array

#Find shortest repeating substring
#Does the stupid recursive solution work?
#Need a fast function for checking solution

total_cost = 0

def compatible(item,string,cc):
    for i in range(len(string)):
        if value[i] == "?":
            continue
        elif string[i] != item[i]:
            return False
    
    strc = [string.count("r"),
            string.count("o"),
            string.count("y"),
            string.count("g"),
            string.count("b"),
            string.count("v")]
    
    
    #Count letters in string?
        
    if strc[0] > cc[0] or strc[1] > cc[1] or strc[2] > cc[2] or strc[3] > cc[3] or strc[4] > cc[4] or strc[5] > cc[5]:
        return False
    
    return True
    

def calculate_cost(item,string,char_count):
    
    if len(string) == len(item):
        return len(string)
    
    cost = calculate_print(item,string)
    
    #Can stop searching if we find a solution
    if cost <= len(item):
        return cost
    
    
    #I should not continue building in strings that will never work
    #But how do I find them?
    
    #Problem is that this is a depth first search!
    #Need to make it a breadth first one!
    
    if True or compatible(item,string,char_count):
        return min(
                    cost,
                    calculate_cost(item, string+"r",char_count),
                    calculate_cost(item, string+"o",char_count),
                    calculate_cost(item, string+"y",char_count),
                    calculate_cost(item, string+"g",char_count),
                    calculate_cost(item, string+"b",char_count),
                    calculate_cost(item, string+"v",char_count))
    return len(item)+1
    
def calculate_print(item,string):
    
    if len(string) == 0:
        return len(item)+1
    
    for index in range(len(item)):
        
        if item[index] != string[index % len(string)] and item[index] != "?":
            #Invalid string
            return len(item)+1
    
    return len(string)


for item in data:
   value = item.rstrip()
   print(value)
   
   #Trivial speed-up --- Label must start with unique letters of target
   #I seem to miss some solutions suddenly?
   
   start_word = ""
   for i in range(len(value)):
       if value[i] == "?":
           break
       elif value[i] not in start_word:
           start_word +=value[i]
   
   wildcards = value.count("?")
   char_count = [value.count("r")+wildcards,
                 value.count("o")+wildcards,
                 value.count("y")+wildcards,
                 value.count("g")+wildcards,
                 value.count("b")+wildcards,
                 value.count("v")+wildcards
                 ]
   calculated_cost = calculate_cost(value,"",char_count)
   total_cost += calculated_cost
   
   if calculated_cost >= len(item):
       print("Target word: " + item)
       break
   
print(total_cost)