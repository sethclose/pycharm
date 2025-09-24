import requests
from datetime import datetime
from funcs import *

# Get Sunrise/Sunset times
parameters = {
    "lat":       37.813445,
    "lng":      -122.260127,
    "formatted": 0,
    "tzid":     "America/Los_Angeles",
}
response = requests.get('https://api.sunrise-sunset.org/json', params=parameters)
response.raise_for_status()
sunrise_hour, sunrise_minute = hour_and_minute(response.json()['results']['sunrise'])
sunset_hour, sunset_minute = hour_and_minute(response.json()['results']['sunset'])
print(f"  Sunrise:  {sunrise_hour}:{sunrise_minute}")
print(f"  Sunset:   {sunset_hour}:{sunset_minute}")

# Calculate Time Until Sunrise/Sunset
time_now = datetime.now()
time_until_sunrise = time_diff(sunrise_hour, sunrise_minute, time_now.hour, time_now.minute)
time_until_sunset = time_diff(sunset_hour, sunset_minute, time_now.hour, time_now.minute)
print(f"  Now:      {time_now.strftime('%H:%M')}")
print(f"  Sunrise:  {time_until_sunrise[0]}h {time_until_sunrise[1]}m")
print(f"  Sunset:   {time_until_sunset[0]}h {time_until_sunset[1]}m")

# Send Email
import smtplib
with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
    connection.starttls()
    connection.login(user="sethtester7@gmail.com", password="tdlpmuzjgzkvgran")
    connection.sendmail(
        from_addr="sethtester7@gmail.com",
        to_addrs="sethclose@yahoo.com",
        msg=f"Subject:Sunrise/Sunset\n\n"
            f"Sunrise will be in {time_until_sunrise[0]} hours and {time_until_sunrise[1]} minutes.\n"
            f"Sunset will be in {time_until_sunset[0]} hours and {time_until_sunset[1]} minutes.\n")
    print("  Email:    Sent")

if False:
    # ISS Tracker
    import requests
    import http
    from datetime import datetime
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    if response.status_code != 200:
        problem = f"ISS API Response:  {response.status_code} - {http.HTTPStatus(response.status_code).phrase}"
        #raise Exception(problem)
        #response.raise_for_status()
        print(problem)
    else:
        print('ISS Position:')
        print(f'  longitude: {response.json()['iss_position']['longitude']}')
        print(f'  latitude:  {response.json()['iss_position']['latitude']}')
        print(f'  timestamp: {str(datetime.fromtimestamp(response.json()['timestamp']))}')