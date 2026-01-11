from PIL import Image

# Charger l'image
img = Image.open("mozart.gif").convert("RGB")
pixels = img.load()

width, height = img.size

# Image de sortie
result = Image.new("RGB", (width, height))
out = result.load()

def is_pink(pixel):
    r, g, b = pixel
    return r > 200 and b > 200 and g < 100

# Traitement ligne par ligne
for y in range(height):
    row = [pixels[x, y] for x in range(width)]

    # Trouver la position du "rose"
    shift = 0
    for i, p in enumerate(row):
        if is_pink(p):
            shift = i
            break

    # Rotation circulaire
    row = row[shift:] + row[:shift]

    # Écriture
    for x in range(width):
        out[x, y] = row[x]

result.save("revealed.png")
print("Image révélée : revealed.png")
