from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Loanapplication(BaseModel):
    age: int
    income: float
    loan_amount: float
    employeement_years: int

@app.post("/predict")
def predict_loan(application: Loanapplication):

    if application.income > 50000 and application.employeement_years > 2:
        decision = "Approved"
    else:
        decision = "Rejected"
        
    return {
        "application_age": application.age,
        "decision": decision
    }
print("Hello world")    