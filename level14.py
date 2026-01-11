from PIL import Image

# 1. Charger l'image source (le "fil")
wire = Image.open("wire.png")
pixels = list(wire.getdata())

# 2. Créer l'image cible
size = 100
result = Image.new("RGB", (size, size))
result_pixels = result.load()

# 3. Variables de la spirale
top = 0
bottom = size - 1
left = 0
right = size - 1

i = 0  # index dans wire

# 4. Remplissage en spirale
while left <= right and top <= bottom:

    # gauche → droite
    for x in range(left, right + 1):
        result_pixels[x, top] = pixels[i]
        i += 1
    top += 1

    # haut → bas
    for y in range(top, bottom + 1):
        result_pixels[right, y] = pixels[i]
        i += 1
    right -= 1

    # droite → gauche
    for x in range(right, left - 1, -1):
        result_pixels[x, bottom] = pixels[i]
        i += 1
    bottom -= 1

    # bas → haut
    for y in range(bottom, top - 1, -1):
        result_pixels[left, y] = pixels[i]
        i += 1
    left += 1

result.save("squared_img.png")
print("Image reconstruite : squared_img.png")
