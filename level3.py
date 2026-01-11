with open("input_level4.txt", 'r') as f:
    data = f.read()

rare_s = ""
for i in range(4, len(data)-4):
    if data[i-4].islower() and data[i-3].isupper() and data[i-2].isupper() and data[i-1].isupper() and data[i].islower() and data[i+1].isupper() and data[i+2].isupper() and data[i+3].isupper() and data[i+4].islower():
        rare_s += data[i]
    
print(rare_s)
