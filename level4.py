import requests

url = 'http://www.pythonchallenge.com/pc/def/linkedlist.php'
response = requests.get(url, {"nothing":12345})
previous_res = 12345
while True:
    if response.status_code == 200:
        next_request = response.text.split()[-1]
        try:
            result = int(next_request)
        except (ValueError, TypeError):
            if response.text.find('.html')!=-1:
                print(next_request)
                break
            next_request = int(previous_res)//2
        print(next_request)
    else:
        break
    response = requests.get(url, {"nothing":next_request})
    previous_res = next_request
