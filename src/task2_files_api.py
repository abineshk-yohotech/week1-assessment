
# Week 1 Assessment - Task 2
# Files, REST APIs and Environment Variables

import csv
import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv


# Locate the project and data folders

project = Path(__file__).resolve().parents[1]
data_folder = project / "data"


# 1. Read employee CSV file

print("1. READING EMPLOYEE DATA")

with open(data_folder / "employees.csv", "r",
          encoding="utf-8") as file:

    reader = csv.DictReader(file)
    employees = list(reader)

for employee in employees:
    employee["id"] = int(employee["id"])
    employee["salary"] = int(employee["salary"])


# 2. Write employee data to JSON

with open(data_folder / "employees.json", "w",
          encoding="utf-8") as file:

    json.dump(employees, file, indent=4)

print("Saved: employees.json")


# 3. Filter employees earning above 50000

high_earners = [
    emp for emp in employees
    if emp["salary"] > 50000
]


# 4. Write high earners to CSV

with open(data_folder / "high_earners.csv", "w",
          newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["id", "name", "department", "salary", "city"]
    )

    writer.writeheader()
    writer.writerows(high_earners)

print("Saved: high_earners.csv")

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")


# 5. Load environment variables

print("\n2. ENVIRONMENT VARIABLES")

load_dotenv(project / ".env")

api_key = os.getenv("API_KEY")

if api_key:
    print("API key loaded successfully.")
else:
    print("API key not found.")

# Do not print or expose the API key.


# 6. Fetch user data from a REST API

print("\n3. REST API REQUEST")

url = "https://jsonplaceholder.typicode.com/users"

try:

    response = requests.get(url, timeout=5)
    response.raise_for_status()

    users = response.json()

    print("Status code:", response.status_code)
    print("Total users:", len(users))

    print("\nFirst three users:")

    for user in users[:3]:
        print(
            f"{user['id']} - {user['name']} - {user['email']}"
        )


    # 7. Extract nested JSON fields safely

    print("\n4. NESTED JSON DATA")

    extracted_users = []

    for user in users:

        record = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        }

        extracted_users.append(record)

    for user in extracted_users[:3]:
        print(user["name"], "-", user["city"])


    # 8. Save extracted API results

    with open(data_folder / "users.json", "w",
              encoding="utf-8") as file:

        json.dump(extracted_users, file, indent=4)

    print("Saved: users.json")

except requests.exceptions.Timeout:
    print("Error: Request timed out.")

except requests.exceptions.ConnectionError:
    print("Error: Internet connection failed.")

except requests.exceptions.RequestException as error:
    print("API error:", error)


# 9. Demonstrate HTTP 404 error handling

print("\n5. HTTP 404 ERROR HANDLING")

try:

    response = requests.get(
        url + "/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()
        print("Status code:", response.status_code)

except requests.exceptions.Timeout:
    print("Error: Request timed out.")

except requests.exceptions.ConnectionError:
    print("Error: Internet connection failed.")

except requests.exceptions.RequestException as error:
    print("API error:", error)

print("\nTask 2 execution finished.")
