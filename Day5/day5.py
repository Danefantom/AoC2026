import sys
print(sys.getrecursionlimit())
sys.setrecursionlimit(10000)

filename = "input.txt"

with open(filename, 'r') as f:
    data = f.readlines() # read raw lines into an array

operations = data[0].split(" ") 

#Just add functions by hand lol

def replace(t1,t2,number):
    number_string = str(number)
    number_string = number_string.replace(t1,t2)
    return int(number_string)

def backspace(number):
    number_string = str(number)
    if len(number_string) == 1:
        return 0
    number_string = number_string[0:-1]
    return int(number_string)

def octfunc(number):
    octstring = oct(number)
    octstring = octstring[2:]
    return int(octstring)

def append(t1,number):
    if number == 0:
        return int(t1)
    number_string = str(number)
    number_string = number_string+t1
    return int(number_string)

def multiply(factor, number):
    return factor*number

def divide(factor, number):
    return number // factor


values = {}

def calc(number,values):
    
    if number > 9999 or values.get(number) != None:
        return
    else:
        values[number] = 1
    
    
    calc(replace("0","3",number),values)
    calc(divide(2,number),values)
    calc(append("9",number),values)
    calc(backspace(number),values)
    calc(octfunc(number), values)
    calc(multiply(5,number),values)
    calc(replace("1","9",number),values)
    calc(append("4",number),values)
    calc(multiply(7,number),values)
   
    
    #Test
    """
    calc(append("9", number),values)
    calc(multiply(9,number),values)
    calc(divide(2,number), values)
    calc(replace("1","9",number), values)
    calc(octfunc(number), values)
    calc(backspace(number), values)
    """
    
calc(0,values)

total_sum = 0

for item in values.keys():
    total_sum += item
print(total_sum)
