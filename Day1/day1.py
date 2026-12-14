#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 11:44:50 2026

@author: danielholst
"""

filename = "input1.txt"
with open(filename) as file:
    lines = [line.rstrip() for line in file]

numbers = {}

for item in lines:
    if item not in numbers:
        numbers[item] = 1
    else:
        numbers[item] = numbers[item]+1
        
sorted_dict = sorted(numbers, key=numbers.get, reverse=True)

res = int(sorted_dict[-1])*int(sorted_dict[-2])*int(sorted_dict[-3])