from itertools import groupby

num = "1"
for _ in range(30):
    num = "".join(
        str(len(list(group))) + digit
        for digit, group in groupby(num)
    )

print(len(num))