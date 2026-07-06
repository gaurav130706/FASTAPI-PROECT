from fastapi import FastAPI

app = FastAPI()

customer_risk_profiles = {
    101: {"name": "Ravi", "risk":"low", "Score": 24},
    102: {"name": "Gaurav", "risk":"medium", "Score": 24},
    103: {"name": "Aryan", "risk":"High", "Score": 21}
}

@app.get("/Customer/{customer_id}")
def get_customer_risk(customer_id:int):
    if customer_id not in customer_risk_profiles:
        return {"error":f'customer {customer_id} not found'}
    profile = customer_risk_profiles[customer_id]

    return {
        "customer_id":customer_id,
        "name": profile["name"],
        "risk_level":profile["risk"],
        "score":profile["Score"],
    }

@app.get("/model/{model_name}/Customer/{customer_id}")
def get_model_predicition(model_name: str, customer_id:int):
    return {
        "model": model_name,
        "customer_id": customer_id,
        "predicition": "high risk"
    }
