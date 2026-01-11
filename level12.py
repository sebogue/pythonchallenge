data = open("evil2.gfx", "rb").read()
for i in range(5):
    open('level12_imgs/%d.jpg' % i ,'wb').write(data[i::5])