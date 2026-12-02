import requests, json

url = "https://api.chucknorris.io/jokes/random"
response = requests.get(url)
response_json = response.json()

with open(r"6ICT_PROG_2026_2027\hfst_4 API\oefenmee\chucknorris_data.json", "w") as file:
    json.dump(response_json, file)
    print("Data gedumpt!")
