filename = "input.txt"

with open(filename, 'r') as f:
    data = f.readlines()

for i in range(len(data)):
    datarow = data[i].rstrip()
    data[i] = list(datarow)

original_data = data.copy()
cost = {}
cost["|"] = 2
cost["-"] = 3
cost["F"] = 5
cost["7"] = 7
cost["L"] = 11
cost["J"] = 13

width = len(data[0])
height = len(data)

total_cost = 0

#Move across board from top to bottom
#Stop if no updates was made during the pass
    
nmbr_unknown = 0
for item in data:
    nmbr_unknown+=item.count(".")
print(nmbr_unknown)

def update_board(i,j,pos_con):
    global total_cost, data
    
    #"up","down","left","right"
    
    if pos_con[0] == 1 and pos_con[1] == 1:
        data[i][j] = "|"
        total_cost += cost["|"]*(1+i+j*1000)
        return
    
    if pos_con[0] == 1 and pos_con[2] == 1:
        data[i][j] = "J"
        total_cost += cost["J"]*(1+i+j*1000)
        return
        
    
    if pos_con[0] == 1 and pos_con[3] == 1:
        data[i][j] = "L"
        total_cost += cost["L"]*(1+i+j*1000)
        return
    
    if pos_con[1] == 1 and pos_con[2] == 1:
        data[i][j] = "7"
        total_cost += cost["7"]*(1+i+j*1000)
        return
    
    if pos_con[1] == 1 and pos_con[3] == 1:
        data[i][j] = "F"
        total_cost += cost["F"]*(1+i+j*1000)
        return
    
    if pos_con[2] == 1 and pos_con[3] == 1:
        data[i][j] = "-"
        total_cost += cost["-"]*(1+i+j*1000)
        return
    
    else:
        print("Error at index : " + str(i) + ", " + str(j))
        print(pos_con)
        return
        
def check_neighbours(i,j,pos_con):
    #Already checked corners
    incoming = [0,0,0,0]
    if i != 0:
        tile = data[i-1][j]
        if tile == "#" or tile == "J" or tile == "-" or tile == "L":
            pos_con[2] = 0
        if tile == "|" or tile == "F" or tile == "7":
            incoming[2] = 1
    
    if i != height-1:
        tile = data[i+1][j]
        if tile == "#" or tile == "-" or tile == "7" or tile == "F":
            pos_con[3] = 0
        elif tile == "|" or tile == "L" or tile == "J":
            incoming[3] = 1
    
    if j != 0:
        tile = data[i][j-1]
        if tile == "#" or tile == "|" or tile == "J" or tile == "7":
            pos_con[0] = 0
        elif tile == "-" or tile == "F" or tile == "L":
            incoming[0] = 1
    
    if j != width-1:
        tile = data[i][j+1]
        if tile == "#" or tile == "F" or tile == "|" or tile == "L":
            pos_con[1] = 0
        elif tile == "J" or tile == "7" or tile == "-":
            incoming[1] = 1
            
    if sum(incoming) > 2:
        print("Error - More incoming than possible")
    
    return incoming

def check_implicit(i,j):
    global total_cost,data,nmbr_unknown
    open_con = [1,1,1,1]
    
    if i != 0:
        tile = data[i-1][j]
        if tile == "#" or tile == "J" or tile == "-" or tile == "L":
            open_con[2] = 0
    else:
        open_con[2] = 0
    
    if i != height-1:
        tile = data[i+1][j]
        if tile == "#" or tile == "-" or tile == "7" or tile == "F":
            open_con[3] = 0
    else:
        open_con[3] = 0
    
    if j != 0:
        tile = data[i][j-1]
        if tile == "#" or tile == "|" or tile == "J" or tile == "7":
            open_con[0] = 0
    else:
        open_con[0] = 0
    
    if j != width-1:
        tile = data[i][j+1]
        if tile == "#" or tile == "F" or tile == "|" or tile == "L":
            open_con[1] = 0
    else:
        open_con[1] = 0
            
    if sum(open_con) == 2:
        #Tile is determined!
        nmbr_unknown-=1
        tile_index = int(''.join(map(str, open_con)), 2)
        
        match tile_index:
            
            case 12:
                data[i][j] = "-"
                total_cost += cost["-"]*(1+i+j*1000)
                return True
            case 10:
                data[i][j] = "J"
                total_cost += cost["J"]*(1+i+j*1000)
                return True
            case 9:
                data[i][j] = "7"
                total_cost += cost["7"]*(1+i+j*1000)
                return True
            case 6:
                data[i][j] = "L"
                total_cost += cost["L"]*(1+i+j*1000)
                return True
            case 5:
                data[i][j] = "F"
                total_cost += cost["F"]*(1+i+j*1000)
                return True
            case 3:
                data[i][j] = "|"
                total_cost += cost["|"]*(1+i+j*1000)
                return True
    return False
            
    
for i in range(len(data)):
    print(data[i])
print("")
update_found = True

#Initial board cost
for i in range(height):
    for j in range(width):
        match data[i][j]:
            case "-":
                total_cost += cost["-"]*(1+i+j*1000)
            case "J":
                total_cost += cost["J"]*(1+i+j*1000)
            case "7":
                total_cost += cost["7"]*(1+i+j*1000)
            case "L":
                total_cost += cost["L"]*(1+i+j*1000)
            case "F": 
                total_cost += cost["F"]*(1+i+j*1000)
            case "|": 
                total_cost += cost["|"]*(1+i+j*1000)
        
while update_found:
    update_found = False
    
    #Check possible connections, only determined if equal to two
    for i in range(height):
        for j in range(width):
            
            if data[i][j] != ".":
                continue
            
            #"up","down","left","right"
            pos_con = [1,1,1,1]
            
            if i == 0:
                pos_con[0] = 0
            if j == 0:
                pos_con[2] = 0
            if i == height-1:
                pos_con[1] = 0
            if j == width-1:
                pos_con[3] = 0
            
            #Corner
            if sum(pos_con) == 2:
                if data[i][j] == ".":
                    update_board(i,j,pos_con)
                    update_found = True
                continue
            
            #Already checked corners
            incoming = check_neighbours(i,j,pos_con)
            
            if sum(incoming) == 2:
                #Tile is determined!
                update_found = True
                tile_index = int(''.join(map(str, incoming)), 2)
                
                match tile_index:
                    
                    case 12:
                        data[i][j] = "-"
                        total_cost += cost["-"]*(1+i+j*1000)
                        continue
                    case 10:
                        data[i][j] = "J"
                        total_cost += cost["J"]*(1+i+j*1000)
                        continue
                    case 9:
                        data[i][j] = "7"
                        total_cost += cost["7"]*(1+i+j*1000)
                        continue
                    case 6:
                        data[i][j] = "L"
                        total_cost += cost["L"]*(1+i+j*1000)
                        continue
                    case 5:
                        data[i][j] = "F"
                        total_cost += cost["F"]*(1+i+j*1000)
                        continue
                    case 3:
                        data[i][j] = "|"
                        total_cost += cost["|"]*(1+i+j*1000)
                        continue
            
            #There might still be implicit elements
            new_value = check_implicit(i,j)
            
            if not update_found:
                update_found = new_value
print(total_cost)

for i in range(len(data)):
    print(data[i])
print("")
update_found = True

#Part 2

def check_options(i,j):
    global data
    cands = {"|","F","J","-","7","L"}
    if i != 0:
        tile = data[i-1][j]
        if tile == "#" or tile == "J" or tile == "-" or tile == "L":
            cands.discard("|")
            cands.discard("J")
            cands.discard("L")
        elif tile == "|" or tile == "F" or tile == "7":
            cands.discard("F")
            cands.discard("-")
            cands.discard("7")
            
    if i != height-1:
        tile = data[i+1][j]
        if tile == "#" or tile == "-" or tile == "7" or tile == "F":
            cands.discard("|")
            cands.discard("F")
            cands.discard("7")
            
        elif tile == "|" or tile == "J" or tile == "L":
            cands.discard("-")
            cands.discard("L")
            cands.discard("J")
    if j != 0:
        tile = data[i][j-1]
        if tile == "#" or tile == "|" or tile == "J" or tile == "7":
            cands.discard("-")
            cands.discard("J")
            cands.discard("7")
        elif tile == "F" or tile == "L" or tile == "-":
            cands.discard("|")
            cands.discard("L")
            cands.discard("F")
            
    if j != width-1:
        tile = data[i][j+1]
        if tile == "#" or tile == "F" or tile == "|" or tile == "L":
            cands.discard("-")
            cands.discard("F")
            cands.discard("L")
        elif tile == "J" or tile == "-" or tile == "7":
            cands.discard("|")
            cands.discard("J")
            cands.discard("7")
    
    if i == 0:
        cands.discard("L")
        cands.discard("|")
        cands.discard("J")
    
    
    if i == height-1:
        cands.discard("|")
        cands.discard("F")
        cands.discard("7")
        
    
    if j == 0:
        cands.discard("-")
        cands.discard("J")
        cands.discard("7")
        
    
    if j == width-1:
        cands.discard("-")
        cands.discard("F")
        cands.discard("L")
        
    return cands
    
def check_loop(i,j,i_prev,j_prev):
    max_loop = width*height
    start_i = i 
    start_j = j
    
    step = 1
    
    while step < max_loop:
        
        if (i == start_i) and (j == start_j) and step > 1:
            return True
        
        i_diff = i-i_prev
        j_diff = j-j_prev
        
        i_prev = i
        j_prev = j
        
        match data[i][j]:
            case "-":
                if j_diff == -1:
                    j = j-1
                else:
                    j = j+1
                step+=1
                continue
            
            case "J":
                if i_diff == 1:
                    j = j-1
                else:
                    i=i-1
                step+=1
                continue
                
            case "7":
                if j_diff == 1:
                    i = i+1
                else:
                    j = j-1
                step+=1
                continue
                
            case "L":
                if i_diff == +1:
                    j = j+1
                else:
                    i = i-1
                step+=1
                continue
            
            case "F":
                if j_diff == -1:
                    i=i+1
                else:
                    j=j+1
                step+=1
                continue
            
            case "|":
                if i_diff == 1:
                    i=i+1
                else:
                    i=i-1
                step+=1
                continue
            
            case ".":
                return False
        
        
nmbr_unknown = 0
for item in data:
    nmbr_unknown+=item.count(".")
print(nmbr_unknown)

def loop_pass():
    global total_cost, nmbr_unknown            
    for i in range(height):
        for j in range(width):

            if data[i][j] != ".":
                continue
                
            #print(str(i) + " " + str(j))
            candidate_pieces = check_options(i,j)
            if len(candidate_pieces) == 2:
                # Try one of the pieces?
                cands = list(candidate_pieces)
                cand1 = cands[0]
                cand2 = cands[1]
                
                cand_found = False
                for cand in cands:
                    
                    if cand_found:
                        nmbr_unknown-=1
                        continue
                    
                    data[i][j] = cand
                       
                    # Need to check if it determines nearby pieces
                    #Need to check up pieces
                    
                    #Up
                    if cand == "|" or cand == "L" or cand == "J":
                        if data[i-1][j] == ".":
                            options = check_options(i-1,j)
                            if len(options) == 1:
                                data[i-1][j] = options.pop()
                                
                                if check_loop(i-1,j,i,j):
                                    #Candidate leads to loop!
                                    data[i-1][j] = "."
                                    if data[i][j] == cand1:
                                        data[i][j] = cand2
                                        total_cost += cost[cand2]*(1+i+1000*j)
                                    else:
                                        data[i][j] = cand1
                                        total_cost += cost[cand1]*(1+i+1000*j)
                                    cand_found = True
                                    continue
                                else:
                                    #No loop can not gurantee
                                    data[i-1][j] = "."
                                    data[i][j] = "."
                            elif len(options) == 0:
                                #Option lead to contradiction!
                                data[i-1][j] = "."
                                if data[i][j] == cand1:
                                    data[i][j] = cand2
                                    total_cost += cost[cand2]*(1+i+1000*j)
                                else:
                                    data[i][j] = cand1
                                    total_cost += cost[cand1]*(1+i+1000*j)
                                cand_found = True
                                continue
                            else:
                                data[i][j] = "."
                                
                    #Down
                    if cand == "|" or cand == "F" or cand == "7":
                        if data[i+1][j] == ".":
                            options = check_options(i+1,j)
                            if len(options) == 1:
                                data[i+1][j] = options.pop()
                                
                                if check_loop(i+1,j,i,j):
                                    #Candidate leads to loop!
                                    data[i+1][j] = "."
                                    if data[i][j] == cand1:
                                        data[i][j] = cand2
                                        total_cost += cost[cand2]*(1+i+1000*j)
                                    else:
                                        data[i][j] = cand1
                                        total_cost += cost[cand1]*(1+i+1000*j)
                                    cand_found = True
                                    continue
                                else:
                                    #No loop can not gurantee
                                    data[i+1][j] = "."
                                    data[i][j] = "."
                            elif len(options) == 0:
                                #Option lead to contradiction!
                                data[i+1][j] = "."
                                if data[i][j] == cand1:
                                    data[i][j] = cand2
                                    total_cost += cost[cand2]*(1+i+1000*j)
                                else:
                                    data[i][j] = cand1
                                    total_cost += cost[cand1]*(1+i+1000*j)
                                cand_found = True
                                continue
                            else:
                                data[i][j] = "."
                    
                    #Left
                    if cand == "J" or cand == "7" or cand == "-":
                        if data[i][j-1] == ".":
                            options = check_options(i,j-1)
                            if len(options) == 1:
                                data[i][j-1] = options.pop()
                                
                                if check_loop(i,j-1,i,j):
                                    #Candidate leads to loop!
                                    data[i][j-1] = "."
                                    if data[i][j] == cand1:
                                        data[i][j] = cand2
                                        total_cost += cost[cand2]*(1+i+1000*j)
                                    else:
                                        data[i][j] = cand1
                                        total_cost += cost[cand1]*(1+i+1000*j)
                                    cand_found = True
                                    continue
                                else:
                                    #No loop can not gurantee
                                    data[i][j-1] = "."
                                    data[i][j] = "."
                            elif len(options) == 0:
                                #Option lead to contradiction!
                                data[i][j-1] = "."
                                if data[i][j] == cand1:
                                    data[i][j] = cand2
                                    total_cost += cost[cand2]*(1+i+1000*j)
                                else:
                                    data[i][j] = cand1
                                    total_cost += cost[cand1]*(1+i+1000*j)
                                cand_found = True
                                continue
                            else:
                                data[i][j] = "."
                            
                    #Right
                    if cand == "F" or cand == "-" or cand == "L":
                        if data[i][j+1] == ".":
                            options = check_options(i,j+1)
                            if len(options) == 1:
                                data[i][j+1] = options.pop()
                                
                                if check_loop(i,j+1,i,j):
                                    #Candidate leads to loop!
                                    data[i][j+1] = "."
                                    if data[i][j] == cand1:
                                        data[i][j] = cand2
                                        total_cost += cost[cand2]*(1+i+1000*j)
                                    else:
                                        data[i][j] = cand1
                                        total_cost += cost[cand1]*(1+i+1000*j)
                                    cand_found = True
                                    continue
                                else:
                                    #No loop can not gurantee
                                    data[i][j+1] = "."
                                    data[i][j] = "."
                            elif len(options) == 0:
                                #Option lead to contradiction!
                                data[i][j+1] = "."
                                if data[i][j] == cand1:
                                    data[i][j] = cand2
                                    total_cost += cost[cand2]*(1+i+1000*j)
                                else:
                                    data[i][j] = cand1
                                    total_cost += cost[cand1]*(1+i+1000*j)
                                cand_found = True
                                continue
                            else:
                                data[i][j] = "."
def rule_pass():     
    global total_cost,nmbr_unknown      
    update_found = False
    
    #Check possible connections, only determined if equal to two
    for i in range(height):
        for j in range(width):
            
            if data[i][j] != ".":
                continue
            
            #"up","down","left","right"
            pos_con = [1,1,1,1]
            
            if i == 0:
                pos_con[0] = 0
            if j == 0:
                pos_con[2] = 0
            if i == height-1:
                pos_con[1] = 0
            if j == width-1:
                pos_con[3] = 0
            
            #Corner
            if sum(pos_con) == 2:
                if data[i][j] == ".":
                    update_board(i,j,pos_con)
                    update_found = True
                continue
            
            #Already checked corners
            incoming = check_neighbours(i,j,pos_con)
            
            if sum(incoming) == 2:
                #Tile is determined!
                update_found = True
                nmbr_unknown -= 1
                tile_index = int(''.join(map(str, incoming)), 2)
                
                match tile_index:
                    
                    case 12:
                        data[i][j] = "-"
                        total_cost += cost["-"]*(1+i+j*1000)
                        continue
                    case 10:
                        data[i][j] = "J"
                        total_cost += cost["J"]*(1+i+j*1000)
                        continue
                    case 9:
                        data[i][j] = "7"
                        total_cost += cost["7"]*(1+i+j*1000)
                        continue
                    case 6:
                        data[i][j] = "L"
                        total_cost += cost["L"]*(1+i+j*1000)
                        continue
                    case 5:
                        data[i][j] = "F"
                        total_cost += cost["F"]*(1+i+j*1000)
                        continue
                    case 3:
                        data[i][j] = "|"
                        total_cost += cost["|"]*(1+i+j*1000)
                        continue
            
            #There might still be implicit elements
            new_value = check_implicit(i,j)
            
            if not update_found:
                update_found = new_value
    return update_found

while nmbr_unknown > 0:
    
    while rule_pass():
        print("Rule pass")
        print("Number unknowns: " + str(nmbr_unknown))
        
    loop_pass()
    print("Loop pass")
    print("Number unknowns: " + str(nmbr_unknown))
    
    nmbr_unknown = 0
    for item in data:
        nmbr_unknown+=item.count(".")
    print(nmbr_unknown)
    
print(total_cost)