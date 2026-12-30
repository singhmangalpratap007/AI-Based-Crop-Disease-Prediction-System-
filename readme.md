# AI-Based Crop Disease Prediction System

A web application that classifies a plant-leaf image into a disease/healthy class. The model is trained on PlantVillage, exported to ONNX, and served by a FastAPI backend. A React frontend uploads an image and displays the prediction and related guidance.

## End-to-end flow

```text
PlantVillage dataset
        |
        v
Resize, normalize, augment training images
        |
        v
MobileNetV2 transfer learning and evaluation
        |
        v
ONNX model + ordered class-label JSON
        |
        v
FastAPI loads model and exposes POST /predict-disease
        |
        v
React sends the leaf image and displays the API response
```

## Project layout

```text
.
├── main.py                         # FastAPI app and ONNX inference
├── disease_info.py                 # Disease names and guidance
├── train_disease_model.py          # PlantVillage training and ONNX export
├── requirements.txt                # Backend/inference dependencies
├── disease_model.onnx              # Generated trained model (required to predict)
├── disease_classes.json            # Generated labels in model output order
└── frontend/
    └── crop-disease-prediction/
        ├── src/App.jsx             # React UI and API request
        ├── package.json            # Frontend scripts and dependencies
        └── package-lock.json
```

The model files are generated artifacts. If they are not included in a copy of the project, generate them using the training steps below.

The current disease prediction flow uses `disease_model.onnx` and `disease_classes.json`.

## Requirements

- Python 3.13 is the recommended inference environment for this project. ONNX Runtime must have a wheel for your Python version and operating system.
- Node.js and npm compatible with the Vite version in `frontend/crop-disease-prediction/package.json`.
- Google Colab with a GPU runtime is recommended for training. The training script downloads approximately 820 MB of PlantVillage data on its first run.

The backend `requirements.txt` contains inference dependencies. TensorFlow, TensorFlow Datasets, and `tf2onnx` are training-only dependencies and are installed separately in Colab.

## 1. Train the model with PlantVillage

The training script is designed for Google Colab rather than the local Python 3.15 environment.

1. Open a new notebook at [Google Colab](https://colab.research.google.com/).
2. Select **Runtime → Change runtime type → T4 GPU** (or another available GPU).
3. Upload `train_disease_model.py` using Colab's Files pane.
4. Install the conversion and dataset packages if they are not already available:

   ```python
   !pip install -q tf2onnx tensorflow-datasets
   ```

5. Run the script from a notebook cell:

   ```python
   %run train_disease_model.py
   ```

The script loads PlantVillage with TensorFlow Datasets, then makes an 80% training, 10% validation, and 10% test split. It writes `disease_classes.json` using the label order supplied by the dataset.

Each image is resized to 224 × 224 and processed for MobileNetV2 (pixel values scaled to [-1, 1]). Random flips, rotations, zoom, and contrast changes are applied to training images only.

The model uses ImageNet-pretrained MobileNetV2 as its feature extractor. First, the classifier head is trained while the base is frozen; then the top 40 base layers are fine-tuned. Training runs for up to 15 head-training epochs and 8 fine-tuning epochs, with early stopping and learning-rate reduction. The held-out test accuracy is printed at the end. Use the actual value from your Colab run in reports or presentations; it is not fixed in this README.

After evaluation, `tf2onnx` exports the Keras model to `disease_model.onnx`. The output layer and `disease_classes.json` must stay in the same class order: output index N refers to label N in the JSON file.

Download both files from Colab and put them in the project root, next to `main.py`:

```text
project-root/
├── main.py
├── disease_model.onnx
└── disease_classes.json
```

The API loads the model at process startup. Restart it after replacing either model file.

## 2. Set up and run the backend

Run these commands from the project root.

### Windows PowerShell

```powershell
py -3.13 -m venv .venv313
.\.venv313\Scripts\python.exe -m pip install --upgrade pip
.\.venv313\Scripts\python.exe -m pip install -r requirements.txt
.\.venv313\Scripts\python.exe -m uvicorn main:app --host 0.0.0.0 --port 8000
```

### macOS/Linux

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

The backend listens on port 8000. `0.0.0.0` allows connections through the machine's network interfaces; it does not by itself publish the API to the public internet.

Check model status at [http://localhost:8000/](http://localhost:8000/). A ready API returns:

```json
{
  "message": "Plant Disease Detection API. Visit /docs for Swagger documentation.",
  "disease_model_loaded": true
}
```

Interactive API documentation is available at [http://localhost:8000/docs](http://localhost:8000/docs).

## 3. Build and run the frontend

Open a second terminal:

```bash
cd frontend/crop-disease-prediction
npm ci
npm run lint
npm run build
npm run dev -- --host 0.0.0.0
```

Open [http://localhost:5173/](http://localhost:5173/). Choose a crop, upload or take a leaf photo, and click **Analyze for Disease**. The result or API error is shown below the button.

The frontend currently sends requests to `http://localhost:8000/predict-disease` (see `src/App.jsx`). If the browser and API run on different machines, change that URL to the API machine's reachable address. The backend currently allows all CORS origins for local development; restrict this before a public deployment.

## 4. Call the API directly

The endpoint accepts one multipart form field named `file`. Supported MIME types are JPEG, PNG, and WebP; the maximum upload size is 10 MB.

### Windows PowerShell

```powershell
curl.exe -X POST "http://localhost:8000/predict-disease" `
  -H "accept: application/json" `
  -F "file=@C:\path\to\leaf.jpg;type=image/jpeg"
```

### macOS/Linux

```bash
curl -X POST "http://localhost:8000/predict-disease" \
  -H "accept: application/json" \
  -F "file=@/path/to/leaf.jpg;type=image/jpeg"
```

Do not manually set the multipart `Content-Type` header: `curl` and the browser add the boundary required by multipart form data.

A successful response includes fields like:

```json
{
  "disease": "Display name",
  "isHealthy": false,
  "confidence": 92.4,
  "description": "Description from the disease information lookup.",
  "causes": [],
  "treatment": [],
  "prevention": [],
  "severity": "medium",
  "raw_class": "dataset_class_label"
}
```

The `confidence` is the winning softmax score as a percentage; it is not a calibrated guarantee that the prediction is correct.

## How prediction works

1. FastAPI checks that the model and class-label files exist and loads them into ONNX Runtime.
2. The endpoint validates the uploaded file and reads it into memory.
3. Pillow converts it to RGB and resizes it to 224 × 224.
4. NumPy applies the same [-1, 1] normalization used during training.
5. ONNX Runtime runs the model on the CPU and returns class scores.
6. The API selects the highest-scoring class, looks up its label in `disease_classes.json`, and adds guidance from `disease_info.py`.
7. The frontend renders the JSON response.

The crop dropdown is currently a frontend selection only; its value is not sent to the API. The model predicts across all of its output classes.

## Troubleshooting

### `503 Service Unavailable` / “Disease model is not loaded”

- Confirm both `disease_model.onnx` and `disease_classes.json` are in the project root.
- Start Uvicorn from the project root, because the backend looks for these filenames relative to its working directory.
- Confirm ONNX Runtime is installed in the same Python environment used to start Uvicorn:

  ```powershell
  .\.venv313\Scripts\python.exe -m pip show onnxruntime
  ```

- Check the `/` status endpoint, then restart Uvicorn after adding or replacing model files.
- If pip reports no matching ONNX Runtime distribution, use a Python version supported by ONNX Runtime for your OS. Python 3.15 currently has no compatible wheel in this setup.

### `400 Unsupported file type`

Upload a JPEG, PNG, or WebP image and ensure the request has the correct file MIME type.

### `400 Image exceeds 10 MB limit`

Resize or compress the image and upload it again.

### The frontend cannot reach the API

Make sure the backend is listening on port 8000. If the frontend is opened on another device, replace `localhost` in the frontend API URL with the backend machine's LAN address and confirm firewall rules allow the connection.

## Limitations and deployment notes

- PlantVillage images are collected in relatively controlled conditions; field photos with different lighting, backgrounds, or camera quality may perform differently.
- The displayed confidence is a softmax score and may not reflect real-world accuracy.
- The selected crop is not currently used to filter model predictions.
- The API currently has permissive CORS and no authentication. It is intended for local/demo use; public deployment should add appropriate origin restrictions, authentication, HTTPS, and hosting configuration.
- The API reads the uploaded image for inference but does not save it to disk.
