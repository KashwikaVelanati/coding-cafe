import requests

url = "https://githubusercontent.com"
response = requests.get(url)
print("Status code:", response.status_code)

with open("raghav-calendar.ics", "wb") as f:
    f.write(response.content)
