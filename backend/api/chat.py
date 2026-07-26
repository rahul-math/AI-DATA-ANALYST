from fastapi import APIRouter
from pydantic import BaseModel

from services.embeddings import create_embeddings
from services.vector_store import search

from ai import ai
from ai.prompts import SYSTEM_PROMPT


class ChatRequest(BaseModel):
    question: str


router = APIRouter(
    prefix="/chat",
    tags=["AI Chat"]
)


@router.post("/")
async def chat(request: ChatRequest):

    # Convert question to embedding
    query_vector = create_embeddings([request.question])

    # Retrieve relevant dataset rows
    context = search(query_vector)

    if not context:
        return {
            "answer": "No dataset has been indexed. Please upload a dataset first.",
            "context_used": []
        }

    prompt = f"""
You are analyzing tabular data.

==============================
DATASET
==============================

{chr(10).join(context)}

==============================
QUESTION
==============================

{request.question}

==============================
INSTRUCTIONS
==============================

1. Use ONLY the dataset.
2. Never invent values.
3. If the answer isn't present, say so.
4. Use bullet points if helpful.
5. Keep the answer concise.

==============================
ANSWER
==============================
"""

    answer = ai.generate(
        prompt,
        SYSTEM_PROMPT
    )

    return {
        "answer": answer,
        "context_used": context
    }