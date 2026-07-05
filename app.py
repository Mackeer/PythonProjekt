import json

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request):
    with open("data/prices.json", encoding="utf-8") as f:
        cennik = json.load(f)
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "cennik": cennik
        }
    )
