from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.templating import Jinja2Templates

app = FastAPI(title="Calculator API", version="1.0.0")

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


class CalcResult(BaseModel):
    operation: str
    a: float
    b: float
    result: float


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def ui(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request, "index.html", {"request": request})


@app.get("/add", response_model=CalcResult)
def add(a: float = Query(...), b: float = Query(...)) -> CalcResult:
    return CalcResult(operation="add", a=a, b=b, result=a + b)


@app.get("/subtract", response_model=CalcResult)
def subtract(a: float = Query(...), b: float = Query(...)) -> CalcResult:
    return CalcResult(operation="subtract", a=a, b=b, result=a - b)


@app.get("/multiply", response_model=CalcResult)
def multiply(a: float = Query(...), b: float = Query(...)) -> CalcResult:
    return CalcResult(operation="multiply", a=a, b=b, result=a * b)


@app.get("/divide", response_model=CalcResult)
def divide(a: float = Query(...), b: float = Query(...)) -> CalcResult:
    if b == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    return CalcResult(operation="divide", a=a, b=b, result=a / b)

