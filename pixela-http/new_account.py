import requests
user_params = {
    "token": "kj0232fjaj0923fj0j",
    "username": "mysethaccount",
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}
response = requests.post(url="https://pixe.la/v1/users", json=user_params)
print(response.text)

# Accounts I have created
# sethclose SeThCrEaTeDT0K3N
# sethandrew SeThCrEaTeDT0K3N
# mysethaccount kj0232fjaj0923fj0j
