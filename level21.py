# on ouvre le zip avec le mot de passe redavni
# on a 2 fichier : readme.txt et package.pack
# Yes! This is really level 21 in here. 
# And yes, After you solve it, you'll be in level 22!

# Now for the level:

# * We used to play this game when we were kids
# * When I had no idea what to do, I looked backwards.


import zlib
import bz2

logs = ""
with open("level21/package.pack", "rb") as f:
    data = f.read()

while True:
    try:
        data = zlib.decompress(data)
        logs += 'z'
        continue
    except zlib.error:
        pass

    try:
        data = bz2.decompress(data)
        logs += 'b'
        continue
    except OSError:
        pass
    
    if data.endswith(b"\x9cx"):
        data = data[::-1]
        logs += "\n"
        continue
    break  # plus rien à décompresser

with open("level21/package.decompressed", "wb") as f:
    f.write(data)

print("Décompression terminée")

# on a un fichier ascii contenant : sgol ruoy ta kool

print(data[::-1])
# look at your logs
# Donc j'ajoute z pour zlib et b pour bzip2

with open('level21/logs.txt', 'w') as f:
    f.write(logs)
f.close()