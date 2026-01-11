from urllib.request import urlopen
from urllib.parse import quote_plus, unquote_to_bytes
import re, bz2

import requests

# En regardant les cookies du navigateur, on remarque busynothing semblable au niveau 4.
num = '12345'
info = ''
while(True):
    h = urlopen('http://www.pythonchallenge.com/pc/def/linkedlist.php?busynothing='+num)
    raw = h.read().decode("utf-8")
    print(raw)
    cookie = h.getheader("Set-Cookie")
    info += re.search('info=(.*?);', cookie).group(1)
    match = re.search('the next busynothing is (\d+)', raw)
    if match == None:
        break
    else:
        num = match.group(1)
print(info)
res = unquote_to_bytes(info.replace("+", " "))
print(res)
print(bz2.decompress(res).decode())
# is it the 26th already? call his father and inform him that "the flowers are on their way". he'll understand.

# on doit donc appeler le pere de mozart soit leopold 
import xmlrpc.client
class NoGzipTransport(xmlrpc.client.Transport):
    def send_headers(self, connection, headers):
        headers = [
            (k, v) for (k, v) in headers
            if k.lower() != "accept-encoding"
        ]
        super().send_headers(connection, headers)
proxy = xmlrpc.client.ServerProxy(
    "http://www.pythonchallenge.com/pc/phonebook.php",
    transport=NoGzipTransport()
)
print(proxy.phone('Leopold')) # Le nom du père de Mozart 
# 555-VIOLIN

# http://www.pythonchallenge.com/pc/return/violin.html
# on reçoit le message suivant : no! i mean yes! but ../stuff/violin.php.
# on envoit le message the flowers are on their way à cette adresse alors

url = "http://www.pythonchallenge.com/pc/stuff/violin.php"
msg = "the flowers are on their way"
res = requests.get(url, headers = { "Cookie": "info=" + msg})

print(res.content)
# don't you dare to forget the balloons.
# balloons.html