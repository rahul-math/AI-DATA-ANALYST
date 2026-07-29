from pathlib import Path
import shutil
import numpy as np
import pandas as pd

from fastapi import APIRouter, File, UploadFile, HTTPException

from services.profile import profile_dataset
from services.dataset_manager import dataset_manager

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    for col in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            df[col] = df[col].astype(str)

    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df = df.astype(object)
    df = df.where(pd.notnull(df), None)

    return df


@router.post("/")
async def upload_dataset(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No filename provided."
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in [".csv", ".xlsx"]:
        raise HTTPException(
            status_code=400,
            detail="Only CSV and XLSX files are supported."
        )

    save_path = UPLOAD_DIR / file.filename

    with save_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        if extension == ".csv":
            df = pd.read_csv(save_path)
        else:
            df = pd.read_excel(save_path)

    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail=f"Could not read dataset: {str(e)}"
        )

    dataset_manager.set_dataset(df, file.filename)

    preview = (
        clean_dataframe(df.head(5))
        .to_dict(orient="records")
    )

    profile = profile_dataset(df)

    return {
        "success": True,
        "filename": file.filename,
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "profile": profile,
        "preview": preview,
        "message": "Dataset uploaded successfully. Click 'Index Dataset' to enable AI search."
    }