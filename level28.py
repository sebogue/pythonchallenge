from PIL import Image

# http://www.pythonchallenge.com/pc/ring/green.html
im = Image.open('bell.png')
green = list(im.split()[1].getdata())
diff = [abs(a - b) for a, b in zip(green[0::2], green[1::2])]
filtered = list(filter(lambda x: x != 42, diff))
print(bytes(filtered).decode())

# whodunnit().split()[0] ?
# Créateur de python est guido
