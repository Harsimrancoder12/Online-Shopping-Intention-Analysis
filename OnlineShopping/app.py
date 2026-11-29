"""
Online Shopping Intention Analysis - Flask Web Dashboard & Prediction Server.
"""

from __future__ import annotations

from typing import Any

from flask import Flask, jsonify, render_template, request

from model import (
    ALL_INPUT_FEATURES,
    MODEL_LABELS,
    load_or_train_bundle,
    prepare_input_dataframe,
)

app = Flask(__name__)

# Load persisted bundle (or train automatically on first launch)
BUNDLE = load_or_train_bundle()

PRESET_PROFILES: list[dict[str, Any]] = [
    {
        "id": "high_intent",
        "name": "High-Intent Returning Buyer",
        "tag": "Likely Purchase",
        "description": "Deep product exploration, strong page value, and low bounce/exit rates in peak November.",
        "values": {
            "Administrative": 4,
            "Administrative_Duration": 115.0,
            "Informational": 2,
            "Informational_Duration": 64.0,
            "ProductRelated": 36,
            "ProductRelated_Duration": 1480.0,
            "BounceRates": 0.004,
            "ExitRates": 0.014,
            "PageValues": 42.5,
            "SpecialDay": 0.0,
            "Month": "Nov",
            "OperatingSystems": "2",
            "Browser": "2",
            "Region": "1",
            "TrafficType": "2",
            "VisitorType": "Returning_Visitor",
            "Weekend": False,
        },
    },
    {
        "id": "window_shopper",
        "name": "Casual Window Shopper",
        "tag": "Uncertain / Browse",
        "description": "Moderate product browsing without high-value checkout page hits.",
        "values": {
            "Administrative": 1,
            "Administrative_Duration": 25.0,
            "Informational": 0,
            "Informational_Duration": 0.0,
            "ProductRelated": 18,
            "ProductRelated_Duration": 510.0,
            "BounceRates": 0.018,
            "ExitRates": 0.042,
            "PageValues": 0.0,
            "SpecialDay": 0.0,
            "Month": "May",
            "OperatingSystems": "2",
            "Browser": "2",
            "Region": "3",
            "TrafficType": "1",
            "VisitorType": "Returning_Visitor",
            "Weekend": True,
        },
    },
    {
        "id": "quick_bounce",
        "name": "Quick Bounce Exit",
        "tag": "No Purchase",
        "description": "Very brief visit with high bounce and exit rates on first arrival.",
        "values": {
            "Administrative": 0,
            "Administrative_Duration": 0.0,
            "Informational": 0,
            "Informational_Duration": 0.0,
            "ProductRelated": 2,
            "ProductRelated_Duration": 14.0,
            "BounceRates": 0.16,
            "ExitRates": 0.20,
            "PageValues": 0.0,
            "SpecialDay": 0.0,
            "Month": "Mar",
            "OperatingSystems": "1",
            "Browser": "1",
            "Region": "4",
            "TrafficType": "3",
            "VisitorType": "New_Visitor",
            "Weekend": False,
        },
    },
    {
        "id": "promo_buyer",
        "name": "Special Day Promo Buyer",
        "tag": "Seasonal Buyer",
        "description": "New visitor arriving near a promotional holiday with active cart/checkout value.",
        "values": {
            "Administrative": 3,
            "Administrative_Duration": 85.0,
            "Informational": 1,
            "Informational_Duration": 32.0,
            "ProductRelated": 24,
            "ProductRelated_Duration": 960.0,
            "BounceRates": 0.008,
            "ExitRates": 0.021,
            "PageValues": 28.4,
            "SpecialDay": 0.8,
            "Month": "May",
            "OperatingSystems": "3",
            "Browser": "2",
            "Region": "1",
            "TrafficType": "4",
            "VisitorType": "New_Visitor",
            "Weekend": True,
        },
    },
]

DEFAULT_INPUT = PRESET_PROFILES[0]["values"]


def _parse_session_payload(source: dict[str, Any]) -> dict[str, Any]:
    """Extract and validate visitor session inputs from form or JSON payload."""
    parsed: dict[str, Any] = {}
    int_fields = {"Administrative", "Informational", "ProductRelated"}
    float_fields = {
        "Administrative_Duration",
        "Informational_Duration",
        "ProductRelated_Duration",
        "BounceRates",
        "ExitRates",
        "PageValues",
        "SpecialDay",
    }

    for field in ALL_INPUT_FEATURES:
        raw = source.get(field, DEFAULT_INPUT[field])
        if field == "Weekend":
            if isinstance(raw, bool):
                parsed[field] = raw
            else:
                parsed[field] = str(raw).strip().lower() in {"true", "1", "yes", "on"}
        elif field in int_fields:
            parsed[field] = max(0, int(float(raw or 0)))
        elif field in float_fields:
            val = max(0.0, float(raw or 0.0))
            if field in {"BounceRates", "ExitRates", "SpecialDay"}:
                val = min(1.0, val)
            parsed[field] = round(val, 4)
        else:
            parsed[field] = str(raw).strip() or str(DEFAULT_INPUT[field])

    return parsed


def _build_behavioral_insights(
    session_data: dict[str, Any], primary_prob: float, eda: dict[str, Any]
) -> dict[str, Any]:
    """Generate interpretable comparison signals and marketing recommendations."""
    signals = []

    pv = float(session_data["PageValues"])
    avg_pv_buyer = eda["avg_page_value_buyer"]
    avg_pv_non = eda["avg_page_value_non_buyer"]
    if pv >= 15:
        signals.append(
            {
                "label": "Page Value Signal",
                "value": f"{pv:.1f}",
                "benchmark": f"Buyer avg: {avg_pv_buyer:.1f} | Non-buyer avg: {avg_pv_non:.1f}",
                "status": "positive",
                "note": "High page value strongly indicates visits to high-intent funnel pages (cart/checkout).",
            }
        )
    elif pv > 0:
        signals.append(
            {
                "label": "Page Value Signal",
                "value": f"{pv:.1f}",
                "benchmark": f"Buyer avg: {avg_pv_buyer:.1f} | Non-buyer avg: {avg_pv_non:.1f}",
                "status": "neutral",
                "note": "Moderate page value detected; visitor has interacted with conversion-adjacent pages.",
            }
        )
    else:
        signals.append(
            {
                "label": "Page Value Signal",
                "value": "0.0",
                "benchmark": f"Buyer avg: {avg_pv_buyer:.1f} | Non-buyer avg: {avg_pv_non:.1f}",
                "status": "negative",
                "note": "Zero page value indicates the visitor has not yet reached cart or checkout pages.",
            }
        )

    exit_rate = float(session_data["ExitRates"])
    bounce_rate = float(session_data["BounceRates"])
    if exit_rate <= eda["avg_exit_rate_buyer"] * 1.25 and bounce_rate <= 0.03:
        signals.append(
            {
                "label": "Engagement Retention",
                "value": f"Bounce {bounce_rate:.3f} / Exit {exit_rate:.3f}",
                "benchmark": f"Buyer avg exit: {eda['avg_exit_rate_buyer']:.3f}",
                "status": "positive",
                "note": "Low bounce and exit rates reflect sustained multi-page browsing engagement.",
            }
        )
    else:
        signals.append(
            {
                "label": "Engagement Retention",
                "value": f"Bounce {bounce_rate:.3f} / Exit {exit_rate:.3f}",
                "benchmark": f"Non-buyer avg exit: {eda['avg_exit_rate_non_buyer']:.3f}",
                "status": "negative",
                "note": "Elevated bounce or exit rate signals high likelihood of session abandonment.",
            }
        )

    prod_pages = int(session_data["ProductRelated"])
    prod_dur = float(session_data["ProductRelated_Duration"])
    if prod_pages >= 20 or prod_dur >= eda["avg_product_duration_buyer"] * 0.6:
        signals.append(
            {
                "label": "Product Exploration",
                "value": f"{prod_pages} pages ({prod_dur:.0f}s)",
                "benchmark": f"Buyer avg: {eda['avg_product_pages_buyer']:.0f} pages",
                "status": "positive",
                "note": "Deep product catalog browsing aligns with active purchase evaluation.",
            }
        )
    else:
        signals.append(
            {
                "label": "Product Exploration",
                "value": f"{prod_pages} pages ({prod_dur:.0f}s)",
                "benchmark": f"Buyer avg: {eda['avg_product_pages_buyer']:.0f} pages",
                "status": "neutral",
                "note": "Light product browsing so far; personalized recommendations could deepen engagement.",
            }
        )

    if primary_prob >= 0.70:
        tier = "High Purchase Intent"
        recommendation = (
            "Visitor shows strong buying signals. Streamline checkout, highlight express delivery, "
            "and avoid disruptive popups."
        )
    elif primary_prob >= 0.40:
        tier = "Moderate / Persuasion Zone"
        recommendation = (
            "Visitor is evaluating options. Trigger a targeted incentive (e.g., free shipping threshold "
            "or limited-time cart reminder) to convert."
        )
    else:
        tier = "Low Purchase Intent"
        recommendation = (
            "Visitor is likely browsing or about to exit. Surface relevant bestsellers, social proof, "
            "or capture email via an exit-intent offer."
        )

    return {
        "intent_tier": tier,
        "recommendation": recommendation,
        "signals": signals,
    }


def _evaluate_session(session_data: dict[str, Any], selected_model_key: str) -> dict[str, Any]:
    """Run predictions on all 3 trained models and assemble response context."""
    input_df = prepare_input_dataframe(session_data)
    models = BUNDLE["models"]
    metrics_by_key = {m["key"]: m for m in BUNDLE["metrics"]}

    if selected_model_key not in models:
        selected_model_key = BUNDLE["best_model_key"]

    model_predictions = []
    positive_votes = 0
    for key, pipeline in models.items():
        pred = int(pipeline.predict(input_df)[0])
        prob = float(pipeline.predict_proba(input_df)[0][1])
        if pred == 1:
            positive_votes += 1
        model_predictions.append(
            {
                "key": key,
                "display_name": MODEL_LABELS[key],
                "prediction": pred,
                "prediction_label": "Purchase Likely" if pred == 1 else "No Purchase",
                "probability_pct": round(prob * 100, 1),
                "accuracy_pct": round(metrics_by_key[key]["accuracy"] * 100, 1),
                "roc_auc": metrics_by_key[key]["roc_auc"],
                "is_selected": key == selected_model_key,
                "is_best": key == BUNDLE["best_model_key"],
            }
        )

    primary = next(m for m in model_predictions if m["key"] == selected_model_key)
    insights = _build_behavioral_insights(
        session_data, primary["probability_pct"] / 100.0, BUNDLE["eda"]
    )

    return {
        "session_data": session_data,
        "selected_model_key": selected_model_key,
        "primary": primary,
        "model_predictions": model_predictions,
        "positive_votes": positive_votes,
        "total_models": len(model_predictions),
        "insights": insights,
    }


@app.route("/")
def index():
    """Render the main Online Shopping Intention Analysis dashboard."""
    return render_template(
        "index.html",
        eda=BUNDLE["eda"],
        metrics=BUNDLE["metrics"],
        best_model_key=BUNDLE["best_model_key"],
        model_labels=MODEL_LABELS,
        feature_importances=BUNDLE["feature_importances"],
        presets=PRESET_PROFILES,
        default_input=DEFAULT_INPUT,
        train_size=BUNDLE["train_size"],
        test_size=BUNDLE["test_size"],
    )


@app.route("/predict", methods=["POST"])
def predict():
    """Handle form submission and render the detailed prediction result page."""
    try:
        session_data = _parse_session_payload(request.form.to_dict())
        selected_model = request.form.get("model_choice", BUNDLE["best_model_key"])
        result = _evaluate_session(session_data, selected_model)
        return render_template("result.html", **result)
    except (ValueError, TypeError) as exc:
        return (
            render_template(
                "index.html",
                eda=BUNDLE["eda"],
                metrics=BUNDLE["metrics"],
                best_model_key=BUNDLE["best_model_key"],
                model_labels=MODEL_LABELS,
                feature_importances=BUNDLE["feature_importances"],
                presets=PRESET_PROFILES,
                default_input=DEFAULT_INPUT,
                train_size=BUNDLE["train_size"],
                test_size=BUNDLE["test_size"],
                error_message=f"Invalid input detected: {exc}",
            ),
            400,
        )


@app.route("/api/dashboard", methods=["GET"])
def api_dashboard():
    """Return dataset KPIs, model metrics, and feature importances as JSON."""
    return jsonify(
        {
            "eda": BUNDLE["eda"],
            "metrics": BUNDLE["metrics"],
            "best_model_key": BUNDLE["best_model_key"],
            "feature_importances": BUNDLE["feature_importances"],
        }
    )


@app.route("/api/predict", methods=["POST"])
def api_predict():
    """Predict purchase intention for a JSON visitor payload."""
    payload = request.get_json(silent=True) or {}
    try:
        session_data = _parse_session_payload(payload)
        selected_model = str(payload.get("model_choice", BUNDLE["best_model_key"]))
        result = _evaluate_session(session_data, selected_model)
        return jsonify(result)
    except (ValueError, TypeError) as exc:
        return jsonify({"error": f"Invalid payload: {exc}"}), 400


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
