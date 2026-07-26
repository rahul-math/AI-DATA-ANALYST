from fastapi import APIRouter, HTTPException

from services.dataset_manager import dataset_manager
from services.quality_service import QualityService

router = APIRouter(
    prefix="/quality",
    tags=["Data Quality"],
)

@router.get("/")
def quality_report():

    df = dataset_manager.get_dataset()

    if df is None:
        raise HTTPException(
            status_code=400,
            detail="No dataset uploaded."
        )

    report = QualityService.analyze(df)

    return report