import re
import urllib.request, base64

request = urllib.request.Request('http://www.pythonchallenge.com/pc/hex/unreal.jpg')
cred = base64.b64encode(b"butter:fly")
request.add_header("Authorization", "Basic %s" % cred.decode())
response = urllib.request.urlopen(request)

while True:
    try:
        str_numbers = re.findall(r'(\d+)-(\d+)/(\d+)', response.headers['Content-Range'])[0]
        start = str_numbers[0]
        end = str_numbers[1]
        length = str_numbers[2]

        request.headers['Range'] = 'bytes=%i-' % (int(end) + 1)
        response = urllib.request.urlopen(request)
        print(response.read().decode())
    except:
        break

# http://www.pythonchallenge.com/pc/hex/invader.html


request.headers['Range'] = 'bytes=%i-' % (int(length) + 1)
response = urllib.request.urlopen(request)
answer = response.read().decode()

# esrever ni emankcin wen ruoy si drowssap eht
print(answer[::-1])
# the password is your new nickname in reverse
# Donc invader -> redavni

request.headers['Range'] = 'bytes=2123456743-'
response = urllib.request.urlopen(request)
print(response.read().decode())

# and it is hiding at 1152983631.

# request.headers['Range'] = 'bytes=1152983631-'
# response = urllib.request.urlopen(request)

with open("level21.zip", "wb") as f:
    f.write(response.read())
# ca forme copper
# http://www.pythonchallenge.com/pc/hex/copper.html
