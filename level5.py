from urllib.request import urlopen
import pickle

pickle_res = pickle.load(urlopen("http://www.pythonchallenge.com/pc/def/banner.p"))
for tpl in pickle_res:
    print("".join([k * v for k, v in tpl]))