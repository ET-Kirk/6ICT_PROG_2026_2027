import requests,json

url = "https://v2.jokeapi.dev/joke/any?amount=3"
response_json = requests.get(url).json() # Haal JSON uit response.
teller = 0
with open("jokeapi.json","w") as file:
    json.dump(response_json, file)

jokes_lijst = response_json.get("jokes",[])

for grap in jokes_lijst:
    teller = teller +1
    print(f"grap{teller}:")
    if ("joke" in grap):
        print(grap["joke"])     # De grap
    else:
        print(grap["setup"])    # De setup
        print(grap["delivery"]) # De punchline
    print("")
