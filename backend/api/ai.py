from pathlib import Path

import pandas as pd

from fastapi import APIRouter
from fastapi import HTTPException

from services.profile import profile_dataset
from services.statistics import generate_statistics
from services.prompt_builder import build_prompt

from ai import ai
from ai.prompts import SYSTEM_PROMPT


router = APIRouter(
    prefix="/ai",
    tags=["AI Insights"]
)

UPLOAD_DIR = Path("uploads")


@router.post("/{filename}")
async def ai_analysis(filename: str):

    file = UPLOAD_DIR / filename

    if not file.exists():
        raise HTTPException(
            status_code=404,
            detail="Dataset not found."
        )

    if file.suffix.lower() == ".csv":
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    profile = profile_dataset(df)

    statistics = generate_statistics(df)

    prompt = build_prompt(
        profile,
        statistics
    )

    result = ai.generate(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT
    )

    return {
        "analysis": result
    }