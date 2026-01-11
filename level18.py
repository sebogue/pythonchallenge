import gzip
import difflib

d1, d2 = [], []

with gzip.open("deltas.gz") as data:
    for line in data:
        line = line.decode()
        d1.append(line[:53] + "\n")
        d2.append(line[56:])

diff = difflib.Differ().compare(d1, d2)

with open("common.png", "wb") as common, \
     open("only_a.png", "wb") as only_a, \
     open("only_b.png", "wb") as only_b:

    for line in diff:
        hexbytes = line[2:].strip().split()
        bs = bytes(int(b, 16) for b in hexbytes)

        if line.startswith("+"):
            only_b.write(bs)
        elif line.startswith("-"):
            only_a.write(bs)
        else:
            common.write(bs)
