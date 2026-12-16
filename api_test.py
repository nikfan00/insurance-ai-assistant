import requests

response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

print("Status:", response.status_code)
data = response.json()

print("Task:", data["title"])
print("Completed:", data["completed"])
if data["completed"]:
    print("Task is finished!")
else:
    print("Task is not finished yet.")