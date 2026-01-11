import base64, wave

with open("base64.txt",'r') as f:
    encoded_string = f.read()
decoded_bytes = base64.b64decode(encoded_string)

with open("indian.wav", 'wb') as f:
    f.write(decoded_bytes)
f.close()

# on entend sorry dans le wav or http://www.pythonchallenge.com/pc/hex/sorry.html retourne 
# - "what are you apologizing for?" donc probablement mauvais


w = wave.open('indian.wav', 'rb')
h = wave.open("result.wav", "wb")

print(w.getnchannels())
print(w.getsampwidth()) # on remarque 2 samp
print(w.getframerate())

h.setnchannels(w.getnchannels())
h.setsampwidth(w.getsampwidth()//2)
h.setframerate(w.getframerate()*2)

frames = w.readframes(w.getnframes())
h.writeframes(frames)

h.close()
w.close()

# you are an idiot 🎵 ...
# http://www.pythonchallenge.com/pc/hex/idiot.html