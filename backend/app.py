import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from api.upload import router as upload_router
from api.clean import router as clean_router
from api.statistics import router as statistics_router
from api.visualize import router as visualize_router
from api.ai import router as ai_router
from api.index_dataset import router as index_router
from api.chat import router as chat_router
from api.ai_chart import router as ai_chart_router
from api.quality import router as quality_router

load_dotenv()

app = FastAPI(
    title="AI Data Analyst",
    version="1.0.0"
)

# =========================
# CORS Configuration
# =========================

origins = [
    "http://localhost:5173",
]

frontend_url = os.getenv("FRONTEND_URL")

if frontend_url:
    origins.append(frontend_url)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# Create Required Directories
# =========================

uploads_dir = Path("uploads")
uploads_dir.mkdir(parents=True, exist_ok=True)

charts_dir = Path("charts")
charts_dir.mkdir(parents=True, exist_ok=True)

indexes_dir = Path("indexes")
indexes_dir.mkdir(parents=True, exist_ok=True)

# =========================
# Static Files
# =========================

app.mount(
    "/charts",
    StaticFiles(directory=charts_dir),
    name="charts",
)

# =========================
# API Routes
# =========================

#app.include_router(upload_router)
#app.include_router(clean_router)
#app.include_router(statistics_router)
#app.include_router(visualize_router)
#app.include_router(ai_router)
#app.include_router(index_router)
#app.include_router(chat_router)
#app.include_router(ai_chart_router)
#app.include_router(quality_router)

# =========================
# Health Check
# =========================

@app.get("/")
def root():
    return {
        "message": "AI Data Analyst API is running 🚀",
        "status": "success"
    }