from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def home():
    return {"Message": "MY first Api program"}

@app.get("/about")
def about():
    return {"project":"loan risk model", "version":"1.0"}


    