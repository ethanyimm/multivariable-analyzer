from fastapi import FastAPI
from pydantic import BaseModel
from .math_utils import analyze_function
from .plot_utils import plot_surface, plot_contour_with_gradients

from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://127.0.0.1:5500"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class FunctionInput(BaseModel):
    expression: str

@app.post("/analyze")
def analyze(data: FunctionInput):
    return {"critical_points": analyze_function(data.expression)}

@app.post("/plot")
def plot(data: FunctionInput):
    return {
        "surface": plot_surface(data.expression),
        "contour": plot_contour_with_gradients(data.expression)
    }