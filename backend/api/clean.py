from pathlib import Path
import tempfile

import pandas as pd
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from services.cleaning import clean_dataset
from services.dataset_manager import dataset_manager

# NEW IMPORTS
from services.dataset_to_text import dataframe_to_text
from services.embeddings import create_embeddings
from services.vector_store import save_index

router = APIRouter(
    prefix="/clean",
    tags=["Cleaning"]
)

UPLOAD_DIR = Path("uploads")


@router.post("/{filename}")
async def clean_file(filename: str):

    file_path = UPLOAD_DIR / filename

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="Dataset not found."
        )

    # Load dataset
    if file_path.suffix.lower() == ".csv":
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path)

    cleaned_name = f"cleaned_{filename}"
    output_path = UPLOAD_DIR / cleaned_name

    result = clean_dataset(df, output_path)

    # Cleaned dataframe
    cleaned_df = result["dataframe"]

    # Update active dataset
    dataset_manager.set_dataset(
        cleaned_df,
        cleaned_name
    )

    # -----------------------------
    # Rebuild FAISS Index
    # -----------------------------
    texts = dataframe_to_text(cleaned_df)
    vectors = create_embeddings(texts)
    save_index(vectors, texts)

    print(f"Indexed {len(texts)} cleaned rows.")

    # Return summary only
    return result["summary"]


@router.get("/download/csv")
async def download_cleaned_csv():

    df = dataset_manager.get_dataset()

    if df is None:
        raise HTTPException(
            status_code=404,
            detail="No cleaned dataset available."
        )

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".csv"
    )

    df.to_csv(temp_file.name, index=False)

    return FileResponse(
        path=temp_file.name,
        filename="cleaned_dataset.csv",
        media_type="text/csv"
    )


@router.get("/download/excel")
async def download_cleaned_excel():

    df = dataset_manager.get_dataset()

    if df is None:
        raise HTTPException(
            status_code=404,
            detail="No cleaned dataset available."
        )

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".xlsx"
    )

    df.to_excel(
        temp_file.name,
        index=False
    )

    return FileResponse(
        path=temp_file.name,
        filename="cleaned_dataset.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )