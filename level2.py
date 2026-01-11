with open("input_level3.txt", 'r') as f:
    data = f.read()

rare_s = "".join(c for c in data if c.isalpha())
print(rare_s)
