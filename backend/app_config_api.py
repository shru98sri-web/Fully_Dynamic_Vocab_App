"""
JSON configuration endpoint for the Flutter hybrid runtime.
Mount this router in the existing FastAPI application:
    from app_config_api import router as app_config_router
    app.include_router(app_config_router)
"""
from pathlib import Path
import json
from fastapi import APIRouter

router = APIRouter()
CONFIG_PATH = Path(__file__).resolve().parent.parent / "assets" / "config" / "app_config.json"

@router.get("/app/config")
def get_app_config():
    """Return the same schema as assets/config/app_config.json."""
    with CONFIG_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)
