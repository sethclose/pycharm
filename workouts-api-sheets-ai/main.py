import requests
import json
import os
from datetime import datetime

# Get User Info
exercise_info = input("What did you do today?  ")

# Nutrition Request
NUTRITION_ENDPOINT = "https://trackapi.nutritionix.com/v2/natural/exercise"
headers = {
    "x-app-id": os.environ.get("APP_ID"),
    "x-app-key": os.environ.get("API_KEY"),
    "Content-Type": "application/json",
    "Authorization": "Bearer " + os.environ.get("SHEET_TOKEN"),
}
body = {"query": exercise_info}
response_nutritionix = requests.post(NUTRITION_ENDPOINT, headers=headers, json=body)
response_nutritionix.raise_for_status()
with open("data.json", "w") as json_file:
    json.dump(response_nutritionix.json(), json_file, indent=4)

# Sheety
SHEETY_ENDPOINT = "https://api.sheety.co/96b4e2bf688d289bc1784cb67e21ce48/myWorkouts/sheet1"
new_row_data = {
    "sheet1": {
        "date": f"{datetime.now().date():%B %d, %Y}",
        "time": f"{datetime.now().time():%I:%M %p}",
        "exercise": response_nutritionix.json()['exercises'][0]['name'],
        "duration": response_nutritionix.json()['exercises'][0]['duration_min'],
        "calories": response_nutritionix.json()['exercises'][0]['nf_calories'],
    }
}
response = requests.post(url=SHEETY_ENDPOINT, json=new_row_data)
response.raise_for_status()
with open("data.json", "w") as json_file:
    json.dump(response.json(), json_file, indent=4)

# https://replit.com/ is a piece of crap that says it can simply make/hose a web app for you.