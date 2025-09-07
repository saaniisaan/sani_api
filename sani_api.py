import requests
import json
api_url = 'http://api.open-notify.org/astros.json'
response = requests.get(api_url)
status_s = response.status_code
print(status_s)
json_data = response.json()
print(json_data)
print(json_data['number'])
for this_person in json_data['people']:
    print(this_person['name'], this_person['craft']) 
