from pathlib import Path

import pandas as pd
from fastapi import APIRouter, HTTPException

from services.dataset_to_text import dataframe_to_text
from services.embeddings import create_embeddings
from services.vector_store import save_index

router = APIRouter(
    prefix="/index",
    tags=["Vector Index"]
)

UPLOAD_DIR = Path("uploads")

MAX_ROWS = 1000


@router.post("/{filename}")
async def index_dataset(filename: str):

    file = UPLOAD_DIR / filename

    if not file.exists():
        raise HTTPException(
            status_code=404,
            detail="Dataset not found"
        )

    if file.suffix.lower() == ".csv":
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    if len(df) > MAX_ROWS:
        df = df.iloc[:MAX_ROWS]

    texts = dataframe_to_text(df)

    vectors = create_embeddings(
        texts,
        batch_size=32
    )

    save_index(
        vectors,
        texts
    )

    return {
        "success": True,
        "rows_indexed": len(texts),
        "message": "Dataset indexed successfully."
    }