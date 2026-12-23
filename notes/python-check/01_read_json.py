import json
with open("notes/python-check/data.json", encoding="utf-8") as f:
     data= json.load(f)
print(data["name"],data["skills"])
