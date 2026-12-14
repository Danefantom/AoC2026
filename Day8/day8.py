example = "cnksbfmp"
start = 5
length = 100

big_string = example
N = 1

while len(big_string) < start+length:
    
    for i in range(N):
        big_string = big_string + big_string[2*N-i-2]
        
    N+=1
    print(big_string)
password = big_string[start-1:start-1+length]

#%%

#We can just find char at position x recursivly?

#Which level is it found at?

def levelf(index,start_string):
    max_index = len(start_string)-1
    level=0
    while(index > max_index):
        level+=1
        max_index+=level
    return [max_index,level]
    

def letter(index, start_string):
    
    if index < len(start_string):
        return start_string[index]
    
    
    #I need to search the index of it's previous occurance
    
    [i_max,level] = levelf(index, start_string)
    level_start_index = i_max-level
    diff = index-level_start_index
    
    #If diff = 0 it was the first element of the previous level
    #If diff = 1 it was the second element ...
    # ....
    #Remember that they are drawn in reference order
    
    prev_level_start_index = 2*level-diff-1

    return letter(prev_level_start_index,start_string)

start=1315
length=16
index =100000000000000+start-1
retval = ""         
for i in range(length):
    retval += letter(index+i,example)
print(retval)