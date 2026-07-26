from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.dataset_manager import dataset_manager
from services.chart_planner import get_chart_instruction
from services.visualization import generate_ai_visualization

router = APIRouter(
    prefix="/ai-chart",
    tags=["AI Chart Generator"]
)


class ChartRequest(BaseModel):
    question: str


@router.post("/")
def ai_chart(request: ChartRequest):

    if not dataset_manager.has_dataset():
        raise HTTPException(
            status_code=400,
            detail="Please upload a dataset first."
        )

    df = dataset_manager.get_dataset()

    columns = list(df.columns)

    instruction = get_chart_instruction(
        request.question,
        columns
    )

    filename = generate_ai_visualization(
        df,
        instruction
    )

    return {
        "success": True,
        "instruction": instruction,
        "chart": filename
    }