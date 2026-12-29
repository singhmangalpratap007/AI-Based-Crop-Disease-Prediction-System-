from __future__ import annotations

import io
import json
import os
from contextlib import asynccontextmanager
from typing import Any

import numpy as np
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
from pydantic import BaseModel

from disease_info import get_disease_info

# ── Constants ─────────────────────────────────────────────────────────────────
IMG_SIZE = 224
ALLOWED_CONTENT_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_IMAGE_BYTES = 10 * 1024 * 1024  # 10 MB

# ── Global model holders ───────────────────────────────────────────────────────
disease_interpreter = None  # ONNX Runtime inference session
disease_classes: list[str] = []


# ── Lifespan ──────────────────────────────────────────────────────────────────
@asynccontextmanager
async def lifespan(app: FastAPI):
    global disease_interpreter, disease_classes

    onnx_path = "disease_model.onnx"
    classes_path = "disease_classes.json"

    if os.path.exists(onnx_path) and os.path.exists(classes_path):
        try:
            import onnxruntime as ort

            disease_interpreter = ort.InferenceSession(
                onnx_path,
                providers=["CPUExecutionProvider"],
            )

            with open(classes_path, "r", encoding="utf-8") as f:
                disease_classes = json.load(f)

            print(f"✓ Disease model loaded — {len(disease_classes)} classes")
        except Exception as exc:
            print(f"⚠ Disease model failed to load: {exc}")
    else:
        print(
            "⚠ Disease model not found. "
            "Run train_disease_model.py in Google Colab first."
        )

    yield
    print("Shutting down …")


# ── App ───────────────────────────────────────────────────────────────────────
app = FastAPI(
    title="Plant Disease Detection API",
    description="FastAPI service for plant disease detection.",
    version="2.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Helpers ───────────────────────────────────────────────────────────────────
def preprocess_image(image_bytes: bytes) -> np.ndarray:
    """Resize and normalize an image for MobileNetV2 inference."""
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize((IMG_SIZE, IMG_SIZE), Image.LANCZOS)

    arr = np.array(img, dtype=np.float32)

    # MobileNetV2 preprocessing: scale to [-1, 1]
    arr = (arr / 127.5) - 1.0

    return np.expand_dims(arr, axis=0)  # shape: (1, 224, 224, 3)


def run_onnx(session: Any, input_data: np.ndarray) -> np.ndarray:
    """Run a single inference pass with an ONNX Runtime session."""
    input_name = session.get_inputs()[0].name
    outputs = session.run(None, {input_name: input_data})
    return outputs[0][0]  # shape: (number_of_classes,)


# ── Routes ────────────────────────────────────────────────────────────────────
@app.get("/")
def root():
    return {
        "message": (
            "Plant Disease Detection API. "
            "Visit /docs for Swagger documentation."
        ),
        "disease_model_loaded": disease_interpreter is not None,
    }


@app.post("/predict-disease")
async def predict_disease(
    file: UploadFile = File(
        ...,
        description="Leaf image (JPEG/PNG/WebP, maximum 10 MB)",
    ),
):
    """
    Detect plant disease from a leaf image using an ONNX MobileNetV2 model.

    Returns the disease name, confidence score, and agronomic guidance.
    """
    if disease_interpreter is None:
        raise HTTPException(
            status_code=503,
            detail=(
                "Disease model is not loaded. "
                "Run train_disease_model.py in Google Colab first."
            ),
        )

    # ── Validate file ─────────────────────────────────────────────────────────
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Unsupported file type '{file.content_type}'. "
                "Upload a JPEG, PNG, or WebP image."
            ),
        )

    image_bytes = await file.read()

    if len(image_bytes) > MAX_IMAGE_BYTES:
        raise HTTPException(
            status_code=400,
            detail="Image exceeds 10 MB limit.",
        )

    # ── Inference ─────────────────────────────────────────────────────────────
    try:
        input_data = preprocess_image(image_bytes)
        probabilities = run_onnx(disease_interpreter, input_data)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Image processing error: {exc}",
        )

    # ── Parse result ──────────────────────────────────────────────────────────
    predicted_idx = int(np.argmax(probabilities))

    if predicted_idx >= len(disease_classes):
        raise HTTPException(
            status_code=500,
            detail="The model output does not match disease_classes.json.",
        )

    confidence = round(float(probabilities[predicted_idx]) * 100, 1)
    class_name = disease_classes[predicted_idx]

    info = get_disease_info(class_name)
    is_healthy = info.get("severity", "medium") == "none"

    return {
        "disease": info["display_name"],
        "isHealthy": is_healthy,
        "confidence": confidence,
        "description": info["description"],
        "causes": info.get("causes", []),
        "treatment": info.get("treatment", []),
        "prevention": info.get("prevention", []),
        "severity": info.get("severity", "medium"),
        "raw_class": class_name,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )