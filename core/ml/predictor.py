import pandas as pd
import logging
from core.ml.models import load_model

logger = logging.getLogger(__name__)

FEATURE_ORDER = [
    "task_type",
    "complexity",
    "past_performance",
    "hours_available",
    "distractions",
]

def predict_workload(features):
    model = load_model()

    if model is None:
        logger.warning("⚠️ Using fallback estimation (model unavailable)")
        return None

    try:
        df = pd.DataFrame([[features[f] for f in FEATURE_ORDER]], columns=FEATURE_ORDER)
        prediction = model.predict(df)[0]
        return round(float(prediction), 2)
    except Exception as e:
        logger.error("❌ Prediction failed: %s", e)
        return None
