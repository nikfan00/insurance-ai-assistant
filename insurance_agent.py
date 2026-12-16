import json
print("=== Insurance AI Assistant ===")

claim = input("Describe what happened: ")

print("\nReceived claim:")
print(claim)

if "car" in claim.lower():
    print("Category: Vehicle insurance")
elif "bike" in claim.lower():
    print("Category: Bicycle insurance")
else:
    print("Category: Other")

vehicle = "car" if "car" in claim.lower() else "unknown"

claim_data = {
    "description": claim,
    "category": "Vehicle insurance" if "car" in claim.lower() else "Other",
    "vehicle": vehicle
}

print("\nStructured claim:")
print(claim_data)

with open("claim.json", "w") as file:
    json.dump(claim_data, file, indent=4)

print("Claim saved successfully!")