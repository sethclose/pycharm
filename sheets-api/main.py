import requests
from datetime import datetime
import json
import os

SHEETY_SHEET = "sheet1"
SHEETY_ENDPOINT = f"{os.environ.get('URL')}/{SHEETY_SHEET}"
SHEETY_HEADERS = {"Authorization": f"Bearer {os.environ.get('TOKEN')}"}

# Get (GET)
def get_sheet(id_num: int=0) -> int:
    response = requests.get(SHEETY_ENDPOINT, headers=SHEETY_HEADERS)
    response.raise_for_status()
    if id_num == 0:
        id_max = 0
        for row in response.json()[SHEETY_SHEET]:
            id_max = max(id_max, int(row["idNum"]))
        return int(id_max)
    row_num = 0
    for row in response.json()[SHEETY_SHEET]:
        if int(row["idNum"]) == id_num:
            row_num = row["id"]
    return row_num

# Post (ADD)
def post_sheet(id_num: int=None) -> None:
    if id_num is None:
        id_num = get_sheet() + 1
    new_row_data = {
        "sheet1": {
                "idNum":   f"{id_num}",
                "date": f"{datetime.now().date():%B %d, %Y}",
                "time": f"{datetime.now().time():%I:%M %p}",
                "name": f"test name",
                "type": f"test type",
                "description": f"test description",
            }
        }
    response = requests.post(url=SHEETY_ENDPOINT, headers=SHEETY_HEADERS, json=new_row_data)
    response.raise_for_status()
    with open("data.json", "w") as json_file:
        json.dump(response.json(), json_file, indent=4)

# Delete (DEL)
def delete_sheet(id_num: int) -> None:
    row_num = get_sheet(id_num)
    response = requests.delete(url=f"{SHEETY_ENDPOINT}/{row_num}", headers=SHEETY_HEADERS)
    response.raise_for_status()

# Put (POST)
def put_sheet(id_num: int) -> None:
    row_num = get_sheet(id_num)
    new_row_data =  {
        "sheet1": {
                "idNum":   f"{id_num}",
                "date": f"{datetime.now().date():%B %d, %Y}",
                "time": f"{datetime.now().time():%I:%M %p}",
                "name": f"test name + {id_num}",
                "type": f"test type",
                "description": f"test description",
        }
    }
    response = requests.put(url=f"{SHEETY_ENDPOINT}/{row_num}", headers=SHEETY_HEADERS, json=new_row_data)
    response.raise_for_status()

#delete_sheet(2)
#post_sheet()
#put_sheet(1)