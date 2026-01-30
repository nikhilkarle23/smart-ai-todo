from .rule_engine import analyze_task
from .feature_builder import build_features
from core.ml.predictor import predict_workload

def smart_task_decision(task_text, user_context):
    ai_output = analyze_task(task_text)
    features = build_features(ai_output, user_context)
    estimated_time = predict_workload(features)

    return {
        "category": ai_output["category"],
        "priority": ai_output["priority"],
        "complexity": ai_output["complexity"],
        "estimated_time": estimated_time,
    }
