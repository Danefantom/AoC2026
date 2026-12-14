filename = "input.txt"

from functools import lru_cache
with open(filename, 'r') as f:
    data = f.readlines()


data = [item.split() for item in data]
refbook = {}
for i in range(len(data)):
    refbook[data[i][0]] = i 

#Recrusion let's go!
coords_list = {}

#Find all labels
labels = {}

for item in data:
    labels[item[0]] = 1
    if item[3] == "from":
        labels[item[4]] = 1
    if item[2] == "between":
        labels[item[3]] = 1
        labels[item[5]] = 1


@lru_cache()
def find_cords(index):
    
    item = data[index]
    
    if item[2] == "at":
        inter = item[3].split(",")
        retval = [int(inter[0]),int(inter[1])]
        coords_list[item[0]] = retval
        return retval
    
    if item[3] == "from":
        inter = item[2].split(",")
        retval = [int(inter[0]),int(inter[1])]
        new_index = refbook[item[4]]
        ref_val = find_cords(new_index)
        retval[0]+=ref_val[0]
        retval[1]+=ref_val[1]
        coords_list[item[0]] = retval
        return retval
    
    if item[2] =="between":
        new_index1 = refbook[item[3]]
        new_index2 = refbook[item[5]]
        ref_val1 = find_cords(new_index1)
        ref_val2 = find_cords(new_index2)
        retval = [(ref_val1[0]+ref_val2[0])//2,(ref_val1[1]+ref_val2[1])//2]
        coords_list[item[0]] = retval
        return retval
    

mappable = {}
for item in data:
    mappable[item[0]] = "Not found"
    index = refbook[item[0]]
    try:
        mappable[item[0]] = find_cords(index)
    except:
        continue

for item in labels:
    try:
        labels[item] = mappable[item]
    except:
        continue
    
#%%
import numpy as np

index_book = {}
keys = list(labels.keys())
for i in range(len(keys)):
    index_book[keys[i]] = i
A = np.zeros((len(data)*2,len(labels)*2),dtype=np.float64)
b = np.zeros(len(data)*2,dtype=np.float64)

for i in range(len(data)):
    item = data[i]
    if item[2] == "at":
        index = index_book[item[0]]
        inter = item[3].split(",")
        retval = [int(inter[0]),int(inter[1])]
        A[2*i][2*index] += 1
        A[2*i+1][2*index+1] += 1
        b[2*i] += retval[0]
        b[2*i+1] += retval[1]
        
        #print(retval)
    
    if item[3] == "from":
        
        inter = item[2].split(",")
        retval = [int(inter[0]),int(inter[1])]
        print(retval)
        index1 = index_book[item[0]]
        index2 = index_book[item[4]]
        
        A[2*i][2*index1] += 1
        A[2*i+1][2*index1+1] += 1
        
        A[2*i][2*index2] += -1
        A[2*i+1][2*index2+1] += -1
        
        b[2*i] += retval[0]
        b[2*i+1] += retval[1]
        
        continue
        
    if item[2] =="between":
        index1 = index_book[item[0]]
        index2 = index_book[item[3]]
        index3 = index_book[item[5]]
        
        A[2*i][2*index1] += 1
        A[2*i+1][2*index1+1] += 1
        
        A[2*i][2*index2] += -1/2
        A[2*i+1][2*index2+1] += -1/2
        
        A[2*i][2*index3] += -1/2
        A[2*i+1][2*index3+1] += -1/2
        
        continue
        
x = np.linalg.lstsq(A,b)
vals = x[0]
index_x = index_book["SHOVEL"]
cord1 = x[0][2*index_x]
cord2 = x[0][2*index_x+1]
print(str(cord1)+","+str(cord2))

index_x = index_book["X"]
cord1 = x[0][2*index_x]
cord2 = x[0][2*index_x+1]
print(str(cord1)+","+str(cord2))

    