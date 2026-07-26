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


@router.post("/{filename}")
async def index_dataset(filename: str):

    file = UPLOAD_DIR / filename

    if not file.exists():
        raise HTTPException(404, "Dataset not found")

    if file.suffix == ".csv":
        df = pd.read_csv(file)
    else:
        df = pd.read_excel(file)

    texts = dataframe_to_text(df)

    vectors = create_embeddings(texts)

    save_index(vectors, texts)

    return {
        "rows_indexed": len(texts)
    }