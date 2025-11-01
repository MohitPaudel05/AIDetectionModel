# Simple FastAPI host

This repository contains a minimal FastAPI host for the AI detector model.

Files added:
- `main.py` - entrypoint that runs the FastAPI app defined in `train/fastapi.py`.
- `requirements.txt` - minimal dependencies.
- `README.md` - this file.

Model path expected by the app: `D:\jsmodelTraining\ai_detector_model_final.pkl` (used in `train/fastapi.py`).

Quick start (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Open the interactive docs at: http://127.0.0.1:8000/docs
