import zipfile
from PIL import Image

maze = Image.open("maze.png")
directions = [(0,1), (0,-1), (1,0), (-1,0)]
white = (255, 255, 255, 255)
w, h = maze.size

next_map = {}

entrance = (w - 2, 0)
exit = (1, h - 1)
queue = [exit]
while queue:
    pos = queue.pop(0)
    if pos == entrance:
        break
    for d in directions:
        tmp = (pos[0] + d[0], pos[1] + d[1])
        if not tmp in next_map and 0 <= tmp[0] < w and 0 <= tmp[1] < h and maze.getpixel(tmp) != white:
            next_map[tmp] = pos
            queue.append(tmp)

path = []
while pos != exit:
    path.append(maze.getpixel(pos)[0])
    pos = next_map[pos]

open('maze.path','wb').write(bytes(path[1::2]))
# file ./maze.path
# ./maze.path: Zip archive data, at least v2.0 to extract, compression method=deflate
with zipfile.ZipFile('maze.path', 'r') as zip_ref:
    zip_ref.extractall('maze')

# http://www.pythonchallenge.com/pc/hex/lake.html

# unzip ./maze/mybroken.zip
# Archive:  ./maze/mybroken.zip
#   inflating: mybroken.gif             bad CRC 31eddaa4  (should be 383782e7)

# je vois un fichier mybroken.gif avec le mot speed dessus (ouvert dans aprerçu)