from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse,PlainTextResponse

app = FastAPI()

@app.get("/")
def Home():
    return {
        "Welcome, You are at Home Page!"
            }

@app.get("/intro")
def intro():
    return {
        "Name" : "Abhiram Rathnamala",
        "Role" : "Developer",
        "Tag"  : "Balls of steel"
    }

@app.get("/health")
def health():
    return {
        "status":"Healthy",
        "Performance" : "Active"
    }

@app.get("/player")
def player():
    return {
        "Name": "Suryavanshi",
        "Age" : 18,
        "score" : 253,
        "runs" : 204,
        "balls" : 53,
        "Tag" : "Absolute player"
    }

