import requests
import json
from datetime import datetime
# https://docs.pixe.la/
# https://pixe.la/v1/users/sethclose/graphs/graph1.html

# CreateD Account
user_config = {
    "token": "SeThCrEaTeDT0K3N",
    "username": "sethclose",
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}
response = requests.post(url="https://pixe.la/v1/users", json=user_config)
with open("data.txt", "w") as f:
    f.write(f"\n\nUSER\n")
    json.dump(user_config, f, indent=4)
    f.write("\n")
    json.dump(response.json(), f, indent=4)
print(response.text)

# Create Graph
PIXELA_USERNAME = "sethclose"
PIXELA_TOKEN = "SeThCrEaTeDT0K3N"
PIXELA_ENDPOINT = "https://pixe.la/v1/users/"+PIXELA_USERNAME+"/graphs"
header = {"X-USER-TOKEN": PIXELA_TOKEN}
graph_config = {
    "id":       "graph1",
    "name":     "Habit Graph",
    "unit":     "Times",
    "type":     "int",
    "color":    "shibafu",
    "timezone": "America/Los_Angeles",
}
response = requests.post(headers=header, url=PIXELA_ENDPOINT, json=graph_config)
with open("data.txt", "a") as f:
    f.write(f"\n\nGRAPH\n")
    json.dump(graph_config, f, indent=4)
    f.write("\n")
    json.dump(response.json(), f, indent=4)
print(response.text)

# Post to Graph
use_date = datetime.today().strftime("%Y%m%d")
post_config = {"date":use_date, "quantity":"6",}
response = requests.post(headers=header, url=PIXELA_ENDPOINT+"/graph1", json=post_config)
with open("data.txt", "a") as f:
    f.write(f"\n\nPOST {use_date}\n")
    json.dump(post_config, f, indent=4)
    f.write("\n")
    json.dump(response.json(), f, indent=4)
print(response.text)

# Update to Graph
use_date = datetime(year=2025, month=9, day=14).strftime("%Y%m%d")
update_config = {"date":use_date, "quantity":"15",}
response = requests.put(headers=header, url=PIXELA_ENDPOINT+"/graph1/"+use_date, json=update_config)
with open("data.txt", "a") as f:
    f.write(f"\n\nUPDATE {use_date}\n")
    json.dump(update_config, f, indent=4)
    f.write("\n")
    json.dump(response.json(), f, indent=4)
print(response.text)

# Delete from Graph
use_date = datetime(year=2025, month=9, day=14).strftime("%Y%m%d")
delete_config = {"date":use_date,}
response = requests.delete(headers=header, url=PIXELA_ENDPOINT+"/graph1/"+use_date, json=delete_config)
with open("data.txt", "a") as f:
    f.write(f"\n\nDELETE {use_date}\n")
    json.dump(delete_config, f, indent=4)
    f.write("\n")
    json.dump(response.json(), f, indent=4)
print(response.text)

