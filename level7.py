import re
from urllib.request import urlopen
import png

response = urlopen("http://www.pythonchallenge.com/pc/def/oxygen.png")
(w, h, rgba, dummy) = png.Reader(response).read()
img = list(rgba)
mid = int(h / 2)
l = len(img[mid])
# on récupère le a du rgba, chaque bloc est de 7 pixel de longueur.
res = [chr(img[mid][i]) for i in range(0, l, 4*7) if img[mid][i] == img[mid][i + 1] == img[mid][i + 2]]
hidden = "".join(res)
print(hidden)
nums = re.findall("\d+", hidden)
characters = "".join([chr(int(n)) for n in nums])
print(characters)