from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Loanapplication(BaseModel):
    name: str
    age: int
    income: float
    loan_amount: float
    employeement_years: int

@app.post("/predict")
def predict_Loan(application: Loanapplication):
    approved = (
        application.income > 50000
        and application.age > 25 and 
        application.employeement_years > 3
    )


    return {
        "name": application.name,
        "age": application.age,
        "income": application.income,
        "Loan_amount": application.loan_amount,
        "employeement_years": application.employeement_years,
        "decision": "Approved" if approved else "Rejected"

    }

