import json

text = '{"city": "Lahore", "temp": 31.5, "tags": ["sunny", "hot"]}'

data = json.loads(text)  # JSON string ---> Python dictionary

print(data["city"], data["temp"])

print(data["tags"][0])

report = {"client": "ABC", "paid": True, "amount": 250}

print(json.dumps(report, indent=2))  # Dictionary ---> JSON string

with open("report.json", "w") as f:
    json.dump(report, f, indent=2)  # Save to file