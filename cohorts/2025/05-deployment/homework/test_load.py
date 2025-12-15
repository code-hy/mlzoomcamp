import time
while True:
    sleep(0.1)
    response = requests.post(url, json=client).json()
    print(response)