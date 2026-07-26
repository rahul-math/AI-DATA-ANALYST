from pathlib import Path

import pandas as pd
from fastapi import APIRouter, HTTPException

from services.statistics import generate_statistics

router = APIRouter(
    prefix="/statistics",
    tags=["Statistics"]
)

UPLOAD_DIR = Path("uploads")


@router.post("/{filename}")
async def statistics(filename: str):

    file = UPLOAD_DIR / filename

    if not file.exists():
        raise HTTPException(
            status_code=404,
            detail="Dataset not found."
        )

    if file.suffix == ".csv":
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    return generate_statistics(df)