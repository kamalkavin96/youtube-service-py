from pprint import pprint

import requests

url = "https://hub.docker.com/v2/search/repositories/?query=networking"

r = requests.get(url)

data = r.json()

pprint(data)