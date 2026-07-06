from fastapi import FastAPI

app = FastAPI()

create = [
    {"id": 101, "name": "Ravi", "city": "Bengaluru", "risk": "low"},
    {"id": 102, "name": "Ayush", "city": "Delhi", "risk": "medium"},
    {"id": 103, "name": "Gaurav", "city": "jaipur", "risk": "low"},
    {"id": 104, "name": "Aryan", "city": "Nagpur", "risk": "high"},
    {"id": 105, "name": "Sathwik", "city": "Hydrabaad", "risk": "medium"},
    {"id": 106, "name": "Shubham", "city": "Bengaluru", "risk": "medium"},
    {"id": 107, "name": "Karan", "city": "Delhi", "risk": "high"},
]


@app.get("/customer")
def GetCustomer(city:str, risk:str):
    filtered = [
        c for c in create
        if c["city"] == city and c["risk"] == risk
    ]
    return {
        "city":city,
        "risk":risk,
        "count":len(filtered),
        "results": filtered
    }

