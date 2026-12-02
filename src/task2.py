import csv
import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data"
URL = "https://jsonplaceholder.typicode.com/users"

with open(DATA / "employees.csv", newline="") as f:
    rows = list(csv.DictReader(f))

for r in rows:
    r["id"] = int(r["id"])
    r["salary"] = int(r["salary"])

with open(DATA / "employees.json", "w") as f:
    json.dump(rows, f, indent=2)

high = [r for r in rows if r["salary"] > 50000]
with open(DATA / "high_earners.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(high)

print(f"Rows read: {len(rows)} | High earners: {len(high)}")

load_dotenv()
api_key = os.getenv("API_KEY")
if api_key is None:
    print("Warning: API_KEY not found in .env")

headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

try:
    resp = requests.get(URL, headers=headers, timeout=5)
    resp.raise_for_status()
    users = resp.json()

    for u in users[:3]:
        print(f"{u['id']} - {u['name']} - {u['email']}")

    cleaned = []
    for u in users:
        lat = u.get("address", {}).get("geo", {}).get("lat")
        city = u.get("address", {}).get("city")
        cleaned.append({"id": u.get("id"), "name": u.get("name"),
                        "city": city, "lat": lat})

    with open(DATA / "users.json", "w") as f:
        json.dump(cleaned, f, indent=2)

except requests.exceptions.Timeout:
    print("Request timed out (more than 5 seconds)")
except requests.exceptions.ConnectionError:
    print("Could not connect - check your internet")
except requests.exceptions.HTTPError as err:
    print("HTTP error:", err)

try:
    r = requests.get(f"{URL}/9999", timeout=5)
    if r.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        print("/users/9999 ->", r.status_code)
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.ConnectionError:
    print("Could not connect - check your internet")