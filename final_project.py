#Final Project
#Jay Yang
#Thursday, December 11, 2025

import os
from temperature import Temperature 
folder = "/Users/jay.yang/Documents/IT211/final_project/"

# List everything Python actually sees
print("Files Python sees:")
for f in os.listdir(folder):
    print(f" '{f}' - length: {len(f)}")

try:
#Try to open and read the file line by line
    script_dir = os.path.dirname(os.path.abspath(__file__))
    filename = os.path.join(script_dir,"temperature.txt")
    print(filename)
    with open(filename, "r") as file:
        lines = file.readlines()
    with open(filename, "a") as file:
        file.write("\n")
        for line in lines:
            value_f = float(line.strip())
            temp_f = Temperature(value_f,"F")
            temp_c = temp_f.convertToCelsius()
            file.write(f"\nOriginal Temperature: {temp_f}\n")
            file.write(f"Converted to C: {temp_c}\n")
            
#Exception
except Exception as e:
    print(f"Error:'{e}")        
#Test if exception throwing works
    
temp = Temperature()
temp.set_value(-500.0)





