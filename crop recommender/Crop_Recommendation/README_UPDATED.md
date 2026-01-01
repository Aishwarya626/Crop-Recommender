# Crop Recommendation (Updated UI)

This repo contains a small Flask app that recommends crops based on soil and weather inputs.

Files added for the improved UI:
- `templates/index.html` — Bootstrap-based single page UI.
- `static/css/style.css` — Custom styles for the app.

How to run (Windows PowerShell):

```powershell
cd "C:\VSCODE\Projects\crop prediction\Crop_Recommendation"
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
Start-Process "http://127.0.0.1:5000"
```

Notes:
- The form field names must match those used by `app.py`.
- If the app doesn't start due to package issues, install the listed dependencies manually.
