import requests
import time
import datetime
#https://scratch.mit.edu/projects/475508694/
u2 = ""
offline = 0
old = ""
transcript = []
chars = [
    "+++", "+++", "+++", "+++", "+++", "+++", "+++", "+++", "+++",
    "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z",
    "a", "b", "c", "d", "e", "f", "g", "h", "i", " ",
    "1", "2", "3", "4", "5", "6", "7", "8", "9", "0",
    "_", "+", ".", ":", ";", "'", "[", "]", "}", "{", "\\", "|", "/", "-", "=", "`",
    "~", "?", "!", "@", "#", "$", "%", "^", "&", "*", "(", ")", ">", "<", "error"
]

def decode(x):
    new = ""
    try:
        for i in range(len(x)//2):
            new += chars[int(x[i]+x[i+1]) - 1]
            x = x[1:]
        return new
    except Exception:
        return None

while True:
    try:
        url = "https://clouddata.scratch.mit.edu/logs?projectid=475508694&limit=10&offset=0"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        for entry in data:
            name = entry.get("name")
            value = entry.get("value")
            if name == "☁ u2": #bruh
                if u2 != value:
                    u2 = value
            elif name == "☁ up":
                up = value

        if decode(up) is None or decode(u2) is None:
            raise Exception
        if old != up:
            old = up
            offline = 0
            print(decode(u2))
            print(decode(up))
            transcript.append(decode(u2))
            transcript.append(decode(up))
        else: 
            offline += 1

    except Exception:
        pass
    if offline == 120:
        print("user offline")
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")  
        with open(f"transcript_{timestamp}.txt", "w") as file:  
            for item in transcript:
                file.write(item + "\n")
        print(f"data saved to transcript_{timestamp}.txt") 
        transcript = []
    time.sleep(2)
