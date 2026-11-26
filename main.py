from fastapi import FastAPI, HTTPException,Request
from fastapi.responses import JSONResponse,PlainTextResponse
from starlette.exceptions import HTTPException as starletteHTTPException

app = FastAPI()

@app.get("/", response_class=PlainTextResponse)
def Home():
    return "Welcome, You are at Home Page!"
        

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

@app.exception_handler(starletteHTTPException)
async def httpexception(request:Request, exc:starletteHTTPException):
    return JSONResponse(
        status_code = exc.status_code,
        content={
            "status" : exc.status_code,
            "message": "Given Endpoint is not found, try another !"
        },
    )

    

