from pathlib import Path

import pandas as pd
from fastapi import APIRouter, HTTPException

from services.visualization import generate_visualizations

router = APIRouter(
    prefix="/visualize",
    tags=["Visualization"]
)

UPLOAD_DIR = Path("uploads")


@router.post("/{filename}")
async def visualize(filename: str):

    file = UPLOAD_DIR / filename

    if not file.exists():
        raise HTTPException(404, "Dataset not found")

    if file.suffix == ".csv":
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    charts = generate_visualizations(df)

    return {
        "generated_charts": charts,
        "total": len(charts)
    }