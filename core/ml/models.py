import joblib
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

MODEL_PATH = Path(__file__).resolve().parent / "workload_model.pkl"

def load_model():
    if not MODEL_PATH.exists():
        logger.warning("❌ ML model file not found at %s", MODEL_PATH)
        return None

    try:
        model = joblib.load(MODEL_PATH)
        return model
    except Exception as e:
        logger.error("❌ Failed to load ML model: %s", e)
        return None
